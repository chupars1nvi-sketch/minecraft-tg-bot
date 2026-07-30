import os
from dotenv import load_dotenv


load_dotenv()

def get_token():
    token = os.getenv("tg_token")
    if not token:
        raise ValueError("В файле .env нету токена")
    return token