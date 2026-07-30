from aiogram import types
from aiogram.filters import Command
from bot import dp
from keyboards import get_main_menu, get_main_mmenu, get_main_priv, build_key


@dp.message(Command('start'))
async def cmd_start(message: types.Message):
    await message.answer('Привет я бот для магазина')

@dp.message(Command('help'))
async def cmd_help(message: types.Message):
    await message.answer('Доступные команды: /start /help')

@dp.message(Command("info"))
async def cmd_info(message: types.Message):
    user = message.from_user
    await message.answer(
        f"👤 Ваш профиль:\n"
        f"ID: {user.id}\n"  # <-- Снова показывает реальный ID из Telegram
        f"Имя: {user.first_name}\n"
        f"Username: @{user.username if user.username else 'нет'}"
    )

@dp.message(Command('menu'))
async def cmd_menu(message: types.Message):
    await message.answer(
        'Выберите действие:',
        reply_markup=get_main_menu()
    )

@dp.callback_query()
async def handle_callback(callback: types.CallbackQuery):
    await callback.answer()

    if callback.data == 'catalog':
        await callback.message.answer(
            "Выберите категорию:",
            reply_markup=get_main_mmenu()
        )
    elif callback.data == 'priv':
        await callback.message.answer(
            "Выберите донат:",
            reply_markup=get_main_priv()
        )
    elif callback.data == 'donate_hero':
        await callback.message.answer(
            "🟦 [HERO] — СИНИЙ РАНГ 🟦\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "⚡️ Уникальные возможности статуса:\n"
            "📦 /kit hero — Уникальный стартовый набор предметов\n"
            "🪓 /craft — Виртуальный верстак в любом месте\n"
            "📜 /recipe — Быстро узнать крафт любого предмета\n"
            "📍 /getpos — Моментально узнать свои координаты\n"
            "\n"
            "💰 Срок: Навсегда!\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "Цена: 15 руб",
            reply_markup=build_key()
        )
    elif callback.data == 'donate_titan':
        await callback.message.answer(
            "⬜️ [TITAN] — БЕЛЫЙ РАНГ ⬜️\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "⚡️ Уникальные возможности статуса:\n"
            "📦 /kit titan — Уникальный набор предметов Титана\n"
            "🎩 /hat — Надеть любой блок себе на голову\n"
            "🥩 /feed — Моментально восполнить шкалу голода\n"
            "🔍 /itemdb — Узнать системный ID предмета в руке\n"
            "\n"
            "💰 Срок: Навсегда!\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "Цена: 29 руб",
            reply_markup=build_key()
        )

    elif callback.data == 'donate_avenger':
        await callback.message.answer(
            "🟩 [AVENGER] — ЗЕЛЕНЫЙ РАНГ 🟩\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "⚡️ Уникальные возможности статуса:\n"
            "📦 /kit avenger — Уникальный набор Мстителя\n"
            "🧰 /enderchest — Открыть Эндер-сундук прямо из воздуха\n"
            "🧯 /ext — Мгновенно потушить себя, если горишь\n"
            "🔇 /ignore — Скрыть сообщения назойливого игрока\n"
            "🗑 /clear — Полностью очистить свой инвентарь\n"
            "\n"
            "💰 Срок: Навсегда!\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "Цена: 39 руб",
            reply_markup=build_key()
        )

    elif callback.data == 'donate_overlord':
        await callback.message.answer(
            "🟨 [OVERLORD] — ГОЛУБОЙ РАНГ 🟨\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "⚡️ Уникальные возможности статуса:\n"
            "📦 /kit overlord — Мощный стартовый набор Владыки\n"
            "🔧 /repair — Починить предмет у себя в руках\n"
            "🎯 /near — Сканировать карту и найти игроков поблизости\n"
            "⏰ /ptime — Установить личное время суток для себя\n"
            "\n"
            "💰 Срок: Навсегда!\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "Цена: 45 руб",
            reply_markup=build_key()
        )

    elif callback.data == 'donate_magister':
        await callback.message.answer(
            "🟧 [MAGISTER] — ОРАНЖЕВЫЙ РАНГ 🟧\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "⚡️ Уникальные возможности статуса:\n"
            "📦 /kit magister — Богатый набор Магистра\n"
            "🎭 /nick — Сменить свой игровой никнейм на сервере\n"
            "👁 /invsee — Просматривать чужие инвентари игроков\n"
            "💎 /repair all — Починить абсолютно все вещи в инвентаре\n"
            "❤️ /heal — Мгновенно полностью восстановить здоровье\n"
            "🔒 /tptoggle — Запретить другим отправлять вам запросы на ТП\n"
            "\n"
            "💰 Срок: Навсегда!\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "Цена: 59 руб",
            reply_markup=build_key()
        )

    elif callback.data == 'donate_imperator':
        await callback.message.answer(
            "🟥 [IMPERATOR] — СВЕТЛО-КРАСНЫЙ РАНГ 🟥\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "⚡️ Уникальные возможности статуса:\n"
            "📦 /kit imperator — Великий набор Императора\n"
            "🎒 /kit plus — Дополнительный бонусный набор вещей\n"
            "📢 /broadcast — Написать глобальное объявление на весь экран\n"
            "🕵️ /realname — Узнать настоящий ник игрока под маской\n"
            "⚡️ /lightning — Ударить молнией в точку взгляда\n"
            "\n"
            "💰 Срок: Навсегда!\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "Цена: 69 руб",
            reply_markup=build_key()
        )

    elif callback.data == 'donate_dragon':
        await callback.message.answer(
            "🟪 [DRAGON] — ФИОЛЕТОВЫЙ РАНГ 🟪\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "⚡️ Уникальные возможности статуса:\n"
            "📦 /kit dragon — Высший набор Дракона\n"
            "👑 /kit pluspro — Дополнительный Мега-Набор топовых ресурсов\n"
            "🦅 /fly — Включить режим свободного полёта по карте\n"
            "🎁 /grant — Возможность выдавать донат другим игрокам\n"
            "☀️ /sun — Установить ясную погоду в мире\n"
            "🌧 /rain — Установить пасмурную и дождливую погоду\n"
            "🌙 /night — Установить темную ночь в игровом мире\n"
            "☀️ /day — Установить светлый день в игровом мире\n"
            "\n"
            "💰 Срок: Навсегда!\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "Цена: 89 руб",
            reply_markup=build_key()
        )
    elif callback.data == 'back_menu':
        await callback.message.delete()
        await callback.message.answer(
            'Вы в меню услуг!',
        reply_markup=get_main_mmenu()
        )
