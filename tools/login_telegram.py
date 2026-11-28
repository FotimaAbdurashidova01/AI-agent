from pyrogram import Client, filters
from environs import Env
import asyncio
import os

env = Env()
env.read_env()

app = Client("my_account", api_id=env.str("API_ID"), api_hash=env.str("API_HASH"))

async def send_message(chat_id, message):
    """Send a message to a chat. chat_id can be a user ID, username with @, or phone number."""
    await app.start()
    try:
        await app.send_message(chat_id, message)
        print(f"Message sent to {chat_id}")
    except Exception as e:
        print(f"Error sending message: {e}")
    finally:
        await app.stop()

@app.on_message(filters.private)
async def handle_private_message(client, message):
    if message.from_user.id == 1274378031:
        return
    print(f"Received private message from {message.from_user.first_name}: {message.text}") 
    print(f"User ID: {message.from_user.id}, Username: @{message.from_user.username}")
    print("------------------------------")
    photos_generator = app.get_chat_photos(message.from_user.id, limit=1)

    try:
        first_photo = await anext(photos_generator)
    except StopAsyncIteration:
        print(f"No profile photos found for user {message.from_user.id}")
        return None

    # Ensure the download directory exists
    os.makedirs("media", exist_ok=True)    
    # Download the photo
    await app.download_media(
        message=first_photo,
        file_name=f"media/{message.from_user.id}.jpg"
    )

if __name__ == "__main__":
    # asyncio.run(send_message("me", "Nima gap ukam"))
    app.run()