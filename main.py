from fastapi import FastAPI
import requests

app = FastAPI()

BOT_TOKEN = "YOUR_BOT_TOKEN"
CHAT_ID = -1001234567890
TG_API_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"


def format_telegram_message(data: dict) -> str:
    labels = {
        "contact": "📱 Контакт",
        "name": "👤 Имя",
        "project_type": "📌 Тип проекта",
        "budget": "💰 Бюджет",
        "comment": "💬 Комментарий"
    }

    lines = ["📨 *Новая заявка с сайта*"]

    for key, label in labels.items():
        if key in data and data[key]:
            lines.append(f"{label}: {data[key]}")

    return "\n".join(lines)


@app.post("/send")
async def send_form(data: dict):
    text = format_telegram_message(data)

    response = requests.post(
        TG_API_URL,
        json={
            "chat_id": CHAT_ID,
            "text": text,
            "parse_mode": "Markdown"
        }
    )

    if response.status_code != 200:
        return {"status": "error", "details": response.text}

    return {"status": "ok"}
