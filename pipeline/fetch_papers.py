"""Download the papers in sources/registry.yaml that may be fetched, and record which versions were fetched.

Only entries marked `allow_fetch: true` in the registry are fetched. The flag records a manual
licence check, so an entry without it is treated as `allow_fetch: false` and never downloaded.

Allowed entries are fetched in one of three ways:
  - arxiv.org URL: the PDF is downloaded to sources/articles/<arxiv id>v<version>.pdf. A URL with a
    version (e.g. .../abs/2405.10938v2) gets that version; a URL without one gets the latest
    version, as reported by the arXiv API.
  - a `pdf_url` field (journal and proceedings papers whose `url` is a landing page): that PDF is
    downloaded to sources/articles/<id>.pdf.
  - any other URL (blog posts): the page's main text, without menus, footers or scripts, is
    extracted with trafilatura and saved to sources/articles/<id>.txt.

sources/manifest.yaml maps each registry id to its source, file path and fetch date (and, for
arXiv papers, the arXiv id and version). The path is under `article_path`.
pipeline/distill.py and evaluation/plagarism_check.py both read it to find the files. Each run
adds new entries to the existing manifest (or starts one, if there is none yet).

A paper already in the manifest whose PDF is in sources/articles/ is skipped, so it is not
downloaded again. Downloads pause 3 seconds between requests, as arXiv asks of scripts.
sources/articles/ is gitignored, so the articles stay out of the repo.

Run it from anywhere: python pipeline/fetch_papers.py
"""

from pathlib import Path
import re
import urllib.request
import yaml
from datetime import date
import time
from tqdm import tqdm
import trafilatura

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "sources" / "articles"
HEADERS = {"User-Agent": "eval-science-advisor source fetcher"}   # some sites refuse Python's default user agent

_ARXIV_ID_RE = re.compile(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})(?:v(\d+))?")


def parse_arxiv_url(url: str) -> tuple[str, int | None]:

    """'https://arxiv.org/abs/2405.10938v2' -> ('2405.10938', 2)
    'https://arxiv.org/pdf/2405.10938'   -> ('2405.10938', None)"""

    match = _ARXIV_ID_RE.search(url)
    if match is None:
        raise ValueError(f"Could not find an arxiv ID in URL: {url!r}")
    arxiv_id, version = match.groups()
    return arxiv_id, int(version) if version else None


def resolve_latest_version(arxiv_id: str) -> int:
    """Asks the arXiv API for the paper's current version number."""
    url = f"https://arxiv.org/api/query?id_list={arxiv_id}"
    xml = urllib.request.urlopen(url).read().decode()    # The response contains links like 'http://arxiv.org/abs/2405.10938v2'
    match = re.search(rf"{re.escape(arxiv_id)}v(\d+)", xml)
    if match is None:
        raise ValueError(f"Could not find a version for arXiv ID {arxiv_id!r} in the API response")
    return int(match.group(1))


def download_pdf(arxiv_id: str, version: int, out_dir: Path) -> Path:
    """Download https://arxiv.org/pdf/{id}v{version} to out_dir/{id}v{version}.pdf"""
    url = f"https://arxiv.org/pdf/{arxiv_id}v{version}"
    out_path = out_dir / f"{arxiv_id}v{version}.pdf"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(urllib.request.urlopen(url).read())
    return out_path


def fetch_arxiv_paper(url: str, out_dir: Path) -> dict: 
    """
    Download an arXiv paper as a PDF and return the version for documentation purposes.
    
    Returns e.g.: {"arxiv_id": "2405.10938", "version": 2, "pdf_path": Path("sources/articles/2405.10938v2.pdf")}
    """
    arxiv_id, version = parse_arxiv_url(url)  
    if version is None:
        version = resolve_latest_version(arxiv_id)
    pdf_path = download_pdf(arxiv_id, version, out_dir)
    return {"arxiv_id": arxiv_id, "version": version, "pdf_path": pdf_path}


def download(url: str) -> bytes:
    request = urllib.request.Request(url, headers=HEADERS)
    return urllib.request.urlopen(request).read()


def fetch_pdf(url: str, out_path: Path) -> Path:
    """Download the PDF at url (e.g. a journal paper) to out_path."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(download(url))
    return out_path


def fetch_web_page(url: str, out_path: Path) -> Path:
    """Save the main text of the web page at url (e.g. a blog post) to out_path."""
    text = trafilatura.extract(download(url))
    if not text:
        raise ValueError(f"Could not extract any text from {url!r}")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text)
    return out_path

# --- Run ----------------------------------------------------------------------

# Load the registry 
entries = yaml.safe_load((ROOT / "sources" / "registry.yaml").read_text())

# Keep only the entries cleared for fetching (a missing flag counts as false)
allowed = [entry for entry in entries if entry.get('allow_fetch') is True]
not_allowed = [entry['id'] for entry in entries if entry.get('allow_fetch') is not True]

# Loop through allowed entries, fetch and save
manifest_path = ROOT / "sources" / "manifest.yaml"
manifest = {}
if manifest_path.exists():
    manifest = yaml.safe_load(manifest_path.read_text()) or {}
progress = tqdm(allowed, desc="Fetching papers", unit="paper")
for entry in progress:
    progress.set_postfix_str(entry['id'])   # show which paper is being fetched

    if entry['id'] in manifest and (ROOT / manifest[entry['id']]['article_path']).exists():
        continue   # already downloaded

    if "arxiv.org" in entry['url']:
        time.sleep(3)   # arXiv asks scripts to pause between requests
        result = fetch_arxiv_paper(entry['url'], OUT_DIR)
        manifest[entry['id']] = {
            "arxiv_id": result["arxiv_id"],
            "version": result["version"],
            "article_path": str(result["pdf_path"].relative_to(ROOT)),
            "fetched": date.today(),
        }
    elif "pdf_url" in entry:
        path = fetch_pdf(entry['pdf_url'], OUT_DIR / f"{entry['id']}.pdf")
        manifest[entry['id']] = {
            "url": entry['pdf_url'],
            "article_path": str(path.relative_to(ROOT)),
            "fetched": date.today(),
        }
    else:
        path = fetch_web_page(entry['url'], OUT_DIR / f"{entry['id']}.txt")
        manifest[entry['id']] = {
            "url": entry['url'],
            "article_path": str(path.relative_to(ROOT)),   # a .txt file, not a PDF
            "fetched": date.today(),
        }


# Save manifest
manifest_path.write_text(yaml.safe_dump(manifest, sort_keys=False))

# Report what was not fetched
print(f"In manifest: {len(manifest)} of {len(entries)} registry entries.")
if not_allowed:
    print(f"Not fetched, allow_fetch is not true ({len(not_allowed)}): {', '.join(not_allowed)}")