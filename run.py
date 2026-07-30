import asyncio
import logging
from bot import bot, dp

import commands

async def main():
     logging.basicConfig(level=logging.INFO)

     print("Bot successfully started")
     print(f'Proxy: {bot.session.proxy}')

     await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())