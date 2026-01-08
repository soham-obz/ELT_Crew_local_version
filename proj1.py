from strands import Agent
from strands.models import BedrockModel

# Bedrock LLM
bedrock_model = BedrockModel(
    model_id="anthropic.claude-3-sonnet-20240229-v1:0"  # example
)
agent = Agent(model = bedrock_model)
response = agent("Tell me about Amazon Bedrock.")