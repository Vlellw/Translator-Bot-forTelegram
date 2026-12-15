import telebot
from telebot import types
from googletrans import Translator
import os
from docx import Document
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

if not TOKEN:
    raise ValueError("Telegram bot token not found!")

bot = telebot.TeleBot(TOKEN)

translator = Translator()

def choose_language(message):
    keyboard = types.InlineKeyboardMarkup(row_width=1)
    english_button = types.InlineKeyboardButton(text="Английский", callback_data="en")
    german_button = types.InlineKeyboardButton(text="Немецкий", callback_data="de")
    french_button = types.InlineKeyboardButton(text="Французский", callback_data="fr")
    keyboard.add(english_button, german_button, french_button)
    bot.send_message(message.chat.id, "Выберите язык / Choose language / Wählen Sie die Sprache / Choisissez la langue:", reply_markup=keyboard)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    choose_language(message)

@bot.callback_query_handler(func=lambda call: True)
def callback_language(call):
    chat_id = call.message.chat.id
    language = ''
    if call.data == 'en':
        language = 'en'
    elif call.data == 'de':
        language = 'de'
    elif call.data == 'fr':
        language = 'fr'
    bot.send_message(chat_id, "Выбранный язык / Selected language / Ausgewählte Sprache / Langue sélectionnée: " + language.upper())
    bot.send_message(chat_id, "Чтобы продолжить напишите ДАЛЬШЕ")
    bot.register_next_step_handler(call.message, translation_method, language)

def translation_method(message, language):
    chat_id = message.chat.id
    keyboard = types.InlineKeyboardMarkup(row_width=1)
    manual_button = types.InlineKeyboardButton(text="Ручной ввод / Manual input / Manuelle Eingabe / Saisie manuelle", callback_data="manual")
    txt_button = types.InlineKeyboardButton(text="Текстовой файл (.txt) / Text file (.txt) / Textdatei (.txt) / Fichier texte (.txt)", callback_data="txt")
    docx_button = types.InlineKeyboardButton(text="Word документ / Word document (.docx) / Word-Dokument (.docx) / Document Word (.docx)", callback_data="docx")
    keyboard.add(manual_button, txt_button, docx_button)
    bot.send_message(chat_id, "Выберите метод перевода / Choose translation method / Wählen Sie die Übersetzungsmethode / Choisissez la méthode de traduction:", reply_markup=keyboard)

@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    chat_id = call.message.chat.id
    if call.data == 'manual':
        bot.send_message(chat_id, "Введите текст для перевода / Enter text for translation / Geben Sie den zu übersetzenden Text ein / Entrez le texte à traduire:")
        bot.register_next_step_handler(call.message, translate_manual)
    elif call.data == 'txt':
        bot.send_message(chat_id, "Отправьте текстовой файл (.txt) / Send me a text file (.txt) for translation / Senden Sie mir eine Textdatei (.txt) zur Übersetzung / Envoyez-moi un fichier texte (.txt) à traduire:")
        bot.register_next_step_handler(call.message, translate_txt)
    elif call.data == 'docx':
        bot.send_message(chat_id, "Отправьте документ Word (.docx) / Send me a Word document (.docx) for translation / Senden Sie mir ein Word-Dokument (.docx) zur Übersetzung / Envoyez-moi un document Word (.docx) à traduire:")
        bot.register_next_step_handler(call.message, translate_docx)

def translate_manual(message):
    translated_text = translator.translate(message.text, src='ru', dest='en').text
    bot.send_message(message.chat.id, translated_text)

def translate_txt(message):
    file_info = bot.get_file(message.document.file_id)
    downloaded_file = bot.download_file(file_info.file_path)
    with open('input.txt', 'wb') as new_file:
        new_file.write(downloaded_file)
    with open('input.txt', 'r', encoding='utf-8') as f:
        text = f.read()
    translated_text = translator.translate(text, src='ru', dest='en').text
    with open('output.txt', 'w', encoding='utf-8') as f:
        f.write(translated_text)
    with open('output.txt', 'rb') as f:
        bot.send_document(message.chat.id, f)
    os.remove('input.txt')
    os.remove('output.txt')

def translate_docx(message):
    if message.document.mime_type == 'application/vnd.openxmlformats-officedocument.wordprocessingml.document':
        file_info = bot.get_file(message.document.file_id)
        downloaded_file = bot.download_file(file_info.file_path)
        with open('input.docx', 'wb') as new_file:
            new_file.write(downloaded_file)
        doc = Document('input.docx')
        translated_doc = Document()
        for paragraph in doc.paragraphs:
            translated_paragraph = translated_doc.add_paragraph()
            translated_paragraph.text = translator.translate(paragraph.text, src='ru', dest='en').text
        translated_doc.save('output.docx')
        with open('output.docx', 'rb') as f:
            bot.send_document(message.chat.id, f)
        os.remove('input.docx')
        os.remove('output.docx')
    else:
        bot.send_message(message.chat.id, "Пожалуйста отправьте файл .docx / Please send a .docx file / Bitte senden Sie eine .docx-Datei / Veuillez envoyer un fichier .docx")

bot.polling()
