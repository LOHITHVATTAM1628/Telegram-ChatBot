from dotenv import load_dotenv
import os
from aiogram import Bot, Dispatcher, executor, types
from openai import OpenAI
import sys

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

if GROQ_API_KEY:
    client = OpenAI(
        api_key=GROQ_API_KEY,
        base_url="https://api.groq.com/openai/v1"
    )
else:
    print("WARNING: GROQ_API_KEY is not set. Please add it to your environment or .env file.")

class Reference:
    '''
    A class to store the previous responses from the Groq API.
    '''
    def __init__(self) -> None:
        self.response = ""

reference = Reference()
model_name = "llama-3.3-70b-versatile"

# initialize bot and dispatcher
bot = Bot(token=TELEGRAM_BOT_TOKEN)
dp = Dispatcher(bot)

def clear_past():
    """
    A function to clear the previous conversation and context.
    """
    reference.response = ""

@dp.message_handler(commands=['start'])
async def clear(message: types.Message):
    """
    This handler clear the previous conversation and context.
    """
    clear_past()
    await message.reply("The previous conversation and context has been cleared. You can start a new conversation now.")

@dp.message_handler(commands=['start'])
async def welcome(message: types.Message):
    """
    This handler receives messages with '/start' or '/help' command
    """
    await message.reply("Hello! I am your Tele Bot! Created by Lohith. How can I assist you?")

@dp.message_handler(commands=['help'])
async def help(message: types.Message):
    """
    A handler to display the help menu
    """
    help_command = """
    Hi There, I'm Telegram bot created by Lohith! Please follow these commands -
    /start - Start the bot
    /help - Display this help message
    /clear - Clear the chat history
    /ask - Ask a question to the bot
    I hope this helps. :)
    """
    await message.reply(help_command)

@dp.message_handler()
async def chatgpt(message: types.Message):
    """
    A handler to process messages and provide responses using the Groq API.
    """
    if not GROQ_API_KEY:
        await message.reply("Groq API key is not configured. Please set GROQ_API_KEY in your environment or .env file.")
        return

    print(f">>> USER: \n\t{message.text}")

    try:
        response = client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "assistant", "content": reference.response},
                {"role": "user", "content": message.text}
            ]
        )
    except Exception as e:
        await message.reply(f"Sorry, I could not contact the AI service: {e}")
        return

    reference.response = response.choices[0].message.content
    print(f">>> ChatGpt: \n\t{reference.response}")
    await bot.send_message(chat_id=message.chat.id, text=reference.response)

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=False)