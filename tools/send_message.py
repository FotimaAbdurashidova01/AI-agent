import json
import requests
from environs import Env

env = Env()
env.read_env()

def send_message_tool(name: str, text: str) -> str:
    """Use for sending message through the telegram. Input should be name and text"""
    
    with open("/home/shakhob/Desktop/ai agents/10a/tools/users.json", "r", encoding="utf-8") as file:
        users = json.load(file)
    
    if name not in users:
        return "We can't find user"
    
    chat_id = users[name]

    url = f"https://api.telegram.org/bot{env.str("BOT_TOKEN")}/sendMessage"
    payload = {"chat_id": chat_id, "text": text}

    response = requests.post(url, json=payload, timeout=10)

    if response.status_code == 200:
        return f"Successfully send {text} to {name}"
    return "The error occured while sending"