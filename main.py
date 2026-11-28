# Create an event loop before importing Pyrofork/Pyrogram.
# Pyrofork may call asyncio.get_event_loop() during import.
import asyncio

try:
    asyncio.get_event_loop()
except RuntimeError:
    asyncio.set_event_loop(asyncio.new_event_loop())

from bot import Bot, web_app
from pyrogram import compose
from config import *


async def main():
    app = [
        Bot(
            SESSION,
            WORKERS,
            DB_CHANNEL,
            FSUBS,
            TOKEN,
            ADMINS,
            MESSAGES,
            AUTO_DEL,
            DB_URI,
            DB_NAME,
            API_ID,
            API_HASH,
            PROTECT,
            DISABLE_BTN,
        )
    ]
    await compose(app)


async def runner():
    await asyncio.gather(main(), web_app())


if __name__ == "__main__":
    asyncio.run(runner())
