from telethon import TelegramClient
from config import API_ID, API_HASH, FILTERS

client = TelegramClient("session_name", API_ID, API_HASH)

async def fetch_jobs(channel, limit=30):
    jobs = []
    async with client:
        async for msg in client.iter_messages(channel, limit=limit):
            if msg.text:
                # проверяем фильтры
                if any(f.lower() in msg.text.lower() for f in FILTERS):
                    jobs.append({
                        "text": msg.text,
                        "channel": channel
                    })
    return jobs
