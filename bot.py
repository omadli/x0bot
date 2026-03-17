import os
import asyncio
import logging
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.client.default import DefaultBotProperties
from aiogram.types import (
    Message,
    InlineKeyboardMarkup, 
    InlineKeyboardButton, 
    InlineQuery, 
    InlineQueryResultArticle, 
    InputTextMessageContent,
    CallbackQuery
)
from aiogram.utils.keyboard import InlineKeyboardBuilder

load_dotenv()

# Tokenni muhit o'zgaruvchilaridan (yoki .env fayldan) olish
TOKEN = os.getenv("BOT_TOKEN")

# Token borligini tekshirish (agar .env da xato qilsangiz, dastur ogohlantiradi)
if not TOKEN:
    raise ValueError("BOT_TOKEN topilmadi! Iltimos, .env faylini tekshiring yoki Environment Variables'ga qo'shing.")

bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
dp = Dispatcher()

# --- Yordamchi funksiyalar ---

def get_game_keyboard(p1_id: str, p2_id: str, board: str, win_combo: tuple = None, game_over: bool = False): # type: ignore
    """O'yin doskasi (tugmalar)ni yaratish funksiyasi"""
    builder = InlineKeyboardBuilder()
    symbols = {'0': ' ', '1': '❌', '2': '⭕️'}
    
    for i in range(9):
        char = board[i]
        text = symbols[char]
        
        # O'yin tugagan bo'lsa yoki katak bo'sh bo'lmasa uni bosib bo'lmaydigan (ignore) qilamiz
        if game_over or char != '0':
            callback_data = 'ignore'
        else:
            callback_data = f"m:{p1_id}:{p2_id}:{board}:{i}"
            
        # G'oliblik qatori aniqlangan bo'lsa, o'sha 3 ta tugmani "success" (yashil) qilamiz
        if win_combo and i in win_combo:
            button = InlineKeyboardButton(text=text, callback_data=callback_data, style='success')
        else:
            button = InlineKeyboardButton(text=text, callback_data=callback_data)
            
        builder.add(button)
        
    builder.adjust(3, 3, 3) # 3x3 formatda joylashtirish
    
    if game_over:
        # P1 va P2 o'rinlarini almashtirib, "Qayta o'ynash" tugmasini qo'shamiz
        builder.row(InlineKeyboardButton(text="🔄 Qayta o'ynash", callback_data=f"r:{p2_id}:{p1_id}"))
        
    return builder.as_markup()

def check_win(board: str):
    """G'oliblikni aniqlash"""
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8), # Qatorlar
        (0, 3, 6), (1, 4, 7), (2, 5, 8), # Ustunlar
        (0, 4, 8), (2, 4, 6)             # Diagonallar
    ]
    for a, b, c in wins:
        if board[a] != '0' and board[a] == board[b] == board[c]:
            return board[a], (a, b, c) # G'olib (1 yoki 2) va uning chizig'i
    return None, None

def get_turn(board: str):
    """Kimning navbati ekanligini hisoblash. Agar ❌ va ⭕️ lar soni teng bo'lsa navbat ❌ niki"""
    return '1' if board.count('1') == board.count('2') else '2'

def build_game_text(p1_id: str, p2_id: str, turn: str = None, winner: str = None, draw: bool = False): # type: ignore
    """Xabar matnini yasash"""
    text = "🎮 <b>Tic-Tac-Toe (X-O)</b>\n\n"
    text += f"❌ <a href='tg://user?id={p1_id}'>1-O'yinchi</a>\n"
    text += f"⭕️ <a href='tg://user?id={p2_id}'>2-O'yinchi</a>\n\n"
    
    if winner:
        icon = '❌' if winner == '1' else '⭕️'
        winner_id = p1_id if winner == '1' else p2_id
        text += f"🏆 <b>G'OLIB: {icon}</b> (<a href='tg://user?id={winner_id}'>Tabriklaymiz!</a>)"
    elif draw:
        text += "🤝 <b>DURANG!</b> Hech kim yengmadi."
    else:
        icon = '❌' if turn == '1' else '⭕️'
        text += f"👉 Navbat: {icon}"
        
    return text

# --- Handlerlar (Ushlagichlar) ---

@dp.message(CommandStart())
async def command_start_handler(message: Message):
    """Foydalanuvchi botga shaxsiy xabarda /start yozganda ishlaydi"""
    
    # Inline rejimga o'tish uchun qulay tugma yaratamiz
    builder = InlineKeyboardBuilder()
    # switch_inline_query="" orqali foydalanuvchi qaysi chatni tanlasa, 
    # o'sha chatga avtomat bot usernamesi yoziladi
    builder.add(InlineKeyboardButton(
        text="🎮 Do'stlar bilan o'ynash", 
        switch_inline_query=""
    ))
    
    # Bot haqida qisqacha ma'lumot
    text = (
        f"Assalomu alaykum, <b>{message.from_user.mention_html()}</b>!\n\n" # type: ignore
        "Men orqali istalgan chatda (guruhlarda yoki shaxsiy yozishmalarda) "
        "do'stlaringiz bilan <b>Tic-Tac-Toe (X-0)</b> o'ynashingiz mumkin.\n\n"
        "O'yinni boshlash uchun pastdagi tugmani bosing va o'ynashmoqchi "
        "bo'lgan do'stingizni tanlang!"
    )
    
    await message.answer(text, reply_markup=builder.as_markup())
    

@dp.inline_query()
async def inline_query_handler(inline_query: InlineQuery):
    """Inline rejimda qidirganda taklif yuborish"""
    user_id = inline_query.from_user.id
    mention = inline_query.from_user.mention_html()
    markup = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⚔️ O'ynash", callback_data=f"j:{user_id}")]
    ])
    
    result = InlineQueryResultArticle(
        id="ttt_invite",
        title="Tic-Tac-Toe o'ynash 🎮",
        description="Istalgan chatda X-0 o'ynash uchun shu yerni bosing",
        input_message_content=InputTextMessageContent(
            message_text=f"🎮 <b>Tic-Tac-Toe o'yiniga taklif!</b>\n\n❌ {mention}\n⭕️ Kutilmoqda...\n\n<i>Qo'shilish uchun pastdagi tugmani bosing!</i>",
        ),
        reply_markup=markup
    )
    
    await inline_query.answer([result], cache_time=1, is_personal=True)

@dp.callback_query(F.data.startswith('j:'))
async def join_game(callback_query: CallbackQuery):
    """2-o'yinchi (yoki test uchun 1-o'yinchining o'zi) O'ynash tugmasini bosganda"""
    p1_id = callback_query.data.split(':')[1]  # type: ignore
    p2_id = str(callback_query.from_user.id)
    
    # Boshlang'ich bo'sh doska (9 ta nol)
    board = "000000000"
    
    text = build_game_text(p1_id, p2_id, turn='1')
    markup = get_game_keyboard(p1_id, p2_id, board)
    
    # Inline xabarni to'liq o'yin maydoniga aylantiramiz
    await bot.edit_message_text(
        inline_message_id=callback_query.inline_message_id,
        text=text,
        reply_markup=markup,
    )
    await callback_query.answer("O'yin boshlandi! Birinchi navbat ❌ diki.", show_alert=False)

@dp.callback_query(F.data.startswith('m:'))
async def make_move(callback_query: CallbackQuery):
    """Katklardan biri bosilganda ishlaydigan mantiq"""
    _, p1_id, p2_id, board, cell = callback_query.data.split(':')  # type: ignore
    cell = int(cell)
    user_id = str(callback_query.from_user.id)
    
    turn = get_turn(board)
    
    # Navbat tekshiruvi
    if turn == '1' and user_id != p1_id:
        await callback_query.answer("Hozir sizning navbatingiz emas (❌ kutilyapti)!", show_alert=True)
        return
    if turn == '2' and user_id != p2_id:
        await callback_query.answer("Hozir sizning navbatingiz emas (⭕️ kutilyapti)!", show_alert=True)
        return
        
    # Doskani yangilaymiz
    board_list = list(board)
    board_list[cell] = turn
    new_board = "".join(board_list)
    
    # G'olib yoki durangni tekshiramiz
    winner, win_combo = check_win(new_board)
    draw = False
    game_over = False
    
    if winner:
        game_over = True
    elif '0' not in new_board: # Bo'sh katak qolmasa -> Durang
        draw = True
        game_over = True
        
    next_turn = get_turn(new_board)
    
    text = build_game_text(p1_id, p2_id, turn=next_turn, winner=winner, draw=draw)  # type: ignore
    markup = get_game_keyboard(p1_id, p2_id, new_board, win_combo, game_over)  # type: ignore
    
    await bot.edit_message_text(
        inline_message_id=callback_query.inline_message_id,
        text=text,
        reply_markup=markup,
    )
    await callback_query.answer()

@dp.callback_query(F.data.startswith('r:'))
async def replay_game(callback_query: CallbackQuery):
    """Qayta o'ynash tugmasi bosilganda (Rollar almashadi)"""
    _, new_p1_id, new_p2_id = callback_query.data.split(':')  # type: ignore
    user_id = str(callback_query.from_user.id)
    
    # Faqat shu ikkita o'yinchi bosishi mumkin
    if user_id not in (new_p1_id, new_p2_id):
        await callback_query.answer("Siz bu o'yinda ishtirok etmayapsiz!", show_alert=True)
        return
        
    board = "000000000"
    
    text = build_game_text(new_p1_id, new_p2_id, turn='1')
    markup = get_game_keyboard(new_p1_id, new_p2_id, board)
    
    await bot.edit_message_text(
        inline_message_id=callback_query.inline_message_id,
        text=text,
        reply_markup=markup,
    )
    await callback_query.answer("Yangi o'yin boshlandi! X va 0 rollari almashdi.", show_alert=True)

@dp.callback_query(F.data == 'ignore')
async def ignore_click(callback_query: CallbackQuery):
    """Band qilingan yoki tugagan o'yindagi kataklar bosilganda loadingni to'xtatish uchun"""
    await callback_query.answer()

async def main():
    logging.basicConfig(level=logging.INFO)
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except(KeyboardInterrupt, SystemExit):
        print("Bot to'xtatildi.")

