from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def get_main_menu():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text ="Каталог", callback_data="catalog"),
                InlineKeyboardButton(text ="Корзина", callback_data="cart")
            ],
            [
                InlineKeyboardButton(text ="О нас", callback_data="about")
            ]
        ]
    )

def get_main_priv():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
              InlineKeyboardButton(text ="HERO", callback_data="donate_hero"),
              InlineKeyboardButton(text ='TITAN', callback_data="donate_titan")
            ],
            [
              InlineKeyboardButton(text ="AVENGER", callback_data="donate_avenger"),
              InlineKeyboardButton(text ="OVERLORD", callback_data="donate_overlord")
            ],
            [
              InlineKeyboardButton(text ="MAGISTER", callback_data="donate_magister"),
              InlineKeyboardButton(text ="IMPERATOR", callback_data="donate_imperator")
            ],
            [
                InlineKeyboardButton(text = "DRAGON", callback_data="donate_dragon")
            ],
            [
                InlineKeyboardButton(text = "<---", callback_data="back_menu")
            ]
        ]
    )

def get_main_mmenu():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text ="Привелегии", callback_data="priv")
            ],
            [
                InlineKeyboardButton(text ="Валюта", callback_data="virt_money")
            ]
        ]
    )

def build_key():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text ='В разработке', callback_data=builder_build),
            ]
        ]
    )