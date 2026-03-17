# 🎮 Tic-Tac-Toe (X-0) Telegram Bot

Ushbu bot orqali Telegramdagi istalgan chatda (shaxsiy yozishmalar yoki guruhlarda) do'stlaringiz bilan **inline rejimida** X-0 (Tic-Tac-Toe) o'ynashingiz mumkin. 

Bot Python va [Aiogram v3](https://docs.aiogram.dev/) kutubxonasida yozilgan bo'lib, **hech qanday ma'lumotlar bazasidan (database) foydalanmaydi**. O'yinning barcha holati bevosita tugmalardagi `callback_data` ichida saqlanadi. Bu botning o'ta tez va xotiraga bosimsiz ishlashini ta'minlaydi.

🤖 **Ishlab turgan bot (Live Demo):** [@xva0robot](https://t.me/xva0robot)

## ✨ Imkoniyatlari

* **Sof Inline Rejim:** Botni guruhga qo'shish shart emas, istalgan chatda `@bot_username` yozish orqali o'yinni boshlash mumkin.
* **Bazasiz Arxitektura (Stateless):** Ma'lumotlar bazasi talab qilinmaydi, bot o'chib yonsa ham o'yinlar davom etaveradi.
* **Zamonaviy UI:** G'olib bo'lgan qator tugmalari avtomatik yashil rangga (`style="success"`) kiradi.
* **Qayta o'ynash:** O'yin tugagach, bitta tugma orqali "X" va "0" rollarini almashtirib, qayta o'ynash imkoniyati.
* **Start xabari:** Yangi foydalanuvchilar uchun qulay `/start` buyrug'i va inline rejimga o'tkazuvchi tugma.

## 🛠 O'rnatish va Ishga tushirish

### 1. Talablar
* Python 3.8 yoki undan yuqori versiya.
* Git (ixtiyoriy, kodni yuklab olish uchun).

### 2. Loyihani yuklab olish
Loyihani kompyuteringizga yuklab oling va papka ichiga kiring:
```bash
git clone https://github.com/omadli/x0bot
cd x0bot
```

### 3. Virtual muhit (Virtual Environment) yaratish
Muhitni yaratish va faollashtirish (tavsiya etiladi):

```bash
# Windows uchun:
python -m venv venv
venv\Scripts\activate

# Linux / macOS uchun:
python3 -m venv venv
source venv/bin/activate
```

### 4. Kerakli kutubxonalarni o'rnatish
Loyiha ishlashi uchun zarur bo'lgan kutubxonalarni requirements.txt orqali o'rnating:

```bash
pip install -r requirements.txt
```

### 5. Sozlamalar (.env)
Loyihaning asosiy papkasida `.env` nomli fayl yarating va uning ichiga BotFather'dan olingan tokeningizni yozing:

```BOT_TOKEN=123456789:AAHq_bshdhjsGjsjsjsjjsjsjs```

### 6. BotFather sozlamalari (Muhim ⚠️)
Inline rejim ishlashi uchun BotFather orqali botingiz sozlamalarini to'g'rilashingiz kerak:

1. Telegramda **@BotFather** ga kiring.

2. `/mybots` buyrug'ini bering va o'z botingizni tanlang.

3. **Bot Settings -> Inline Mode** ga kiring.

4. **Turn on** tugmasini bosing.

### 7. Botni ishga tushirish
Barcha qadamlarni bajarganingizdan so'ng, botni ishga tushiring:

```bash
python bot.py
```

<hr>
<br>

## 📝 Muallif
Ushbu loyiha to'liq vibe-coding orqali yaratildi.