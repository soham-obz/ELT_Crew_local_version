from .github_client import parse_repo_url, list_repo_files, fetch_file
from .hql_extractor import extract_hql_from_readme

def fetch_hql_from_github(github_url: str) -> dict:
    owner, repo = parse_repo_url(github_url)

    files = list_repo_files(owner, repo)

    hql_files = []
    readme = ""

    for f in files:
        if f["type"] != "file":
            continue

        name = f["name"].lower()

        if name == "readme.md":
            readme = fetch_file(f["download_url"])

        if name.endswith((".hql", ".sql")):
            hql_files.append(fetch_file(f["download_url"]))

    hql_from_readme = extract_hql_from_readme(readme)

    all_hql = []

    if hql_files:
        all_hql.extend(hql_files)

    if hql_from_readme:
        all_hql.append(hql_from_readme)

    hql = "\n\n".join(all_hql)
    
    return {
        "hql": hql
    }
