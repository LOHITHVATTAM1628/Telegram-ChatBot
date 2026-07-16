# 🤖 Telegram AI ChatBot

A simple AI-powered Telegram chatbot built using **Python**, **Aiogram**, and the **Groq API**. The bot can receive messages from Telegram users and generate intelligent responses using a Large Language Model (LLM).

---
<p align="center">
  <img src="https://github.com/user-attachments/assets/b9fb538f-e8d2-4f53-b45d-8a88a0dbc789" width="220"/>
  <img src="https://github.com/user-attachments/assets/b6cc09b4-7dab-4794-9070-cacbbb81d3b6" width="220"/>
  <img src="https://github.com/user-attachments/assets/f74ee922-04bf-4762-9e0e-f0d86e44c108" width="220"/>
</p>

<p align="center">
  <img src="https://github.com/user-attachments/assets/ad26bdcc-dc3e-40a1-84e1-7c0f8eb06943" width="220"/>
  <img src="https://github.com/user-attachments/assets/6eed78b2-51d1-4edc-97c1-67faf10ea64b" width="220"/>
</p>

## 🚀 Features

* 🤖 AI-powered chatbot
* 💬 Real-time Telegram messaging
* 🧠 Groq LLM integration
* 🔐 Secure API key management using `.env`
* 🧹 Clear conversation history
* 📖 Help command for users

---

## 🛠️ Tech Stack

* Python
* Aiogram
* Groq API
* OpenAI Python SDK (Groq Compatible)
* Python Dotenv

---

## 📂 Project Structure

```
Telegram-ChatBot/
│── main.py
│── requirements.txt
│── .env
│── README.md
└── research/
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/LOHITHVATTAM1628/Telegram-ChatBot.git
cd Telegram-ChatBot
```

### 2. Create a Virtual Environment

Using Conda:

```bash
conda create -n telebot python=3.11
conda activate telebot
```

or using Python:

```bash
python -m venv venv
```

Activate the environment.

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
```

---

## ▶️ Run the Project

```bash
python main.py
```

---

## 💬 Available Commands

| Command  | Description                 |
| -------- | --------------------------- |
| `/start` | Start the chatbot           |
| `/help`  | Display available commands  |
| `/clear` | Clear previous conversation |

---

## 📸 Working

1. User sends a message in Telegram.
2. The bot receives the message using Aiogram.
3. The message is sent to the Groq API.
4. Groq generates a response.
5. The bot sends the AI response back to the user.

---

## 📦 Requirements

* Python 3.11+
* Aiogram
* OpenAI Python SDK
* Python Dotenv

---

## 👨‍💻 Author

**Lohith Vattam**

GitHub: https://github.com/LOHITHVATTAM1628

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub!
