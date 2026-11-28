from langchain.agents import create_agent
from environs import Env
from tools.send_message import send_message_tool
from tools.search_image import search_image_tool
from tools.search_browser import search_in_browser_tool
from tools.take_screenshot import take_screenshot_tool
from tools.control_terminal import control_terminal_tool
from memory import checkpointer
import os

env = Env()
env.read_env()

os.environ["OPENAI_API_KEY"] = env.str("OPENAI_API_KEY")

agent = create_agent(
    model="gpt-4o-mini",
    tools=[control_terminal_tool, send_message_tool, search_image_tool, search_in_browser_tool, take_screenshot_tool],
    system_prompt="You are a helpfull assistant",
    checkpointer=checkpointer
)

while True:
    text = input("Enter the task: ")

    if text == 'exit':
        break

    response = agent.invoke(
        {"messages": [{"role": "user", "content": text}]},
        {"configurable": {"thread_id": "1"}},
    )
    
