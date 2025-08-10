# Create This Agent Under 8 Minutes
# This code is a simple example of how to create an agent using the OpenAI API with Gemini model.


import os
from agents import Agent, AsyncOpenAI, OpenAIChatCompletionsModel, Runner, RunConfig
from dotenv import load_dotenv

load_dotenv()

provider = AsyncOpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/"
)

model = OpenAIChatCompletionsModel(
    openai_client=provider,
    model="gemini-2.0-flash"
)

run_config = RunConfig(
    model=model,
    model_provider=provider,
    tracing_disabled=True,
    
)

agent = Agent(
    name="Chat Bot",
    instructions="You are a helpful assistant.",
)

result = Runner.run_sync(
    agent,
    "What is the capital of Pakistan?",
    run_config=run_config
)

print(result.final_output)
