from aiogram import Bot, Dispatcher
from aiogram.client.session.aiohttp import AiohttpSession
from token_config import get_token
from proxy_config import PROXY_URL

#step 0, get token
token = get_token()
#step 1, get proxy
session = AiohttpSession(proxy = PROXY_URL)
#step 3, create bot and make dispatcher
bot = Bot(token=token, session=session)
dp = Dispatcher()