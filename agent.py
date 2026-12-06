# pip install -qU langchain langchain-ollama
from langchain.agents import create_agent
from tools.weather import get_weather
from tools.math import add

agent = create_agent(
    model="ollama:qwen3:8b",
    tools=[get_weather, add],
    system_prompt="You are a helpful assistant",
)

result = agent.invoke(
    {"messages": [{"role": "user", "content": "What's the weather in San Francisco? and add 5 and 10"}]}
)
print(result["messages"][-1].content_blocks)