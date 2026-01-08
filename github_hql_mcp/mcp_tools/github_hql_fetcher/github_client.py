import requests

GITHUB_API = "https://api.github.com"

def parse_repo_url(repo_url: str):
    parts = repo_url.rstrip("/").split("/")
    return parts[-2], parts[-1]

def list_repo_files(owner: str, repo: str, path: str = ""):
    url = f"{GITHUB_API}/repos/{owner}/{repo}/contents/{path}"
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    return resp.json()

def fetch_file(download_url: str) -> str:
    resp = requests.get(download_url, timeout=10)
    resp.raise_for_status()
    return resp.text
