from mcp_tools.github_hql_fetcher.tool import fetch_hql_from_github

if __name__ == "__main__":
    repo_url = "https://github.com/soham-obz/ELT_Client"

    result = fetch_hql_from_github(repo_url)

    print("===== HQL OUTPUT =====")
    print(result["hql"])
