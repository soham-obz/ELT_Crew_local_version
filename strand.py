from strands import Agent
from strands.models import BedrockModel
from github_hql_mcp.mcp_tools.github_hql_fetcher.tool import fetch_hql_from_github

# Bedrock LLM
model = BedrockModel(
    model_id="anthropic.claude-3-sonnet-20240229-v1:0",  # example
    # region="us-east-1"
)

# Agent with strict instruction
agent = Agent(
    model=model,
    system_prompt="""
You are an expert data engineer.
Convert the given HQL query into equivalent PySpark code.
Assume SparkSession is already available as `spark`.
Return ONLY valid PySpark code. No explanation.
"""
)

def hql_to_pyspark(hql_query: str) -> str:
    prompt = f"""
                HQL Query:
                {hql_query}

                Convert this into PySpark DataFrame code.
                """
    response = agent(prompt)
    return response

def github_repo_to_pyspark(github_url: str) -> str:
    # 1. Fetch HQL from GitHub
    result = fetch_hql_from_github(github_url)
    hql = result.get("hql", "").strip()

    if not hql:
        raise ValueError("No HQL found in the GitHub repository")

    # 2. Convert HQL → PySpark using Strands agent
    pyspark_code = hql_to_pyspark(hql)

    return pyspark_code

# Example usage
# hql = """
# FROM User u
# WHERE u.age > 18
# SELECT u.id, u.name
# """

# hql_to_pyspark(hql)
# print(pyspark_code)
repo_url = "https://github.com/soham-obz/ELT_Client"
github_repo_to_pyspark(repo_url)