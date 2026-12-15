```markdown
# Telegram Text Translation Bot

A Python-based Telegram bot that translates text and documents from Russian into English, German, or French.

## ✨ Features

- 🌍 **Multiple Languages** — translate Russian into English, German, or French.
- ⌨️ **Manual Translation** — send text directly to the bot.
- 📄 **TXT File Translation** — upload a `.txt` file and receive its translated version.
- 📝 **Word Document Translation** — upload a `.docx` document and receive a translated Word file.
- 🔘 **Interactive Interface** — select your preferred language and translation method using Telegram inline buttons.

## ⚡ Technologies

<p align="left">
  <img src="https://skillicons.dev/icons?i=python,git,sqlite&theme=dark" alt="Technologies" />
</p>

- **Python** — core programming language.
- **Telegram Bot API** — communication between the bot and Telegram.
- **pyTelegramBotAPI** — Telegram bot implementation.
- **googletrans** — text translation.
- **python-docx** — Word document processing.
- **python-dotenv** — environment variable management.

## 🌐 Supported Languages

| Source Language | Target Languages |
|---|---|
| Russian 🇷🇺 | English 🇬🇧 |
| Russian 🇷🇺 | German 🇩🇪 |
| Russian 🇷🇺 | French 🇫🇷 |

## 🚀 Getting Started

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Vlellw/Translator-Bot-forTelegram.git
cd Translator-Bot-forTelegram
```

### 2. Create a Virtual Environment

It is recommended to use a virtual environment to keep project dependencies isolated.

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install pyTelegramBotAPI googletrans python-docx python-dotenv
```

### 4. Configure Environment Variables

The bot requires a Telegram Bot Token to communicate with Telegram.

**Step 1.** Open [@BotFather](https://t.me/BotFather) in Telegram.

**Step 2.** Create a new bot using `/newbot`, or retrieve a token for an existing bot. If its previous token was exposed, revoke it first using `/revoke`.

**Step 3.** Create your local `.env` file in the root directory of the project.

You can use `.env.example` as a template.

**Step 4.** Add your token to `.env`:

```env
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
```

Replace `your_telegram_bot_token` with your actual token.

**Important:** Never upload your `.env` file or share your Telegram Bot Token publicly.

The `.env` file is excluded from Git using `.gitignore`.

### 5. Run the Bot

Start the bot using:

```bash
python main.py
```

If everything is configured correctly, the bot will start polling for Telegram updates.

## 📖 How to Use

1. Open your Telegram bot.
2. Send `/start` to begin.
3. Select your target language:
   - English
   - German
   - French
4. Type `ДАЛЬШЕ` to continue.
5. Choose your preferred translation method:
   - Manual text input
   - TXT file upload
   - DOCX file upload
6. Send your text or document.
7. Receive the
