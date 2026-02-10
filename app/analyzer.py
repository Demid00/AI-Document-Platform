import requests
import json
import re

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:3b"

def extract_insights(transcript_text: str, crm_json: dict):
    """Извлекает ключевые инсайты для примечаний"""
    insights = {
        "mentions": {
            "TCO": transcript_text.lower().count("tco"),
            "логистика": transcript_text.lower().count("логистика"),
            "окупаемость": transcript_text.lower().count("окупаемость"),
            "риски": transcript_text.lower().count("риск")
        },
        "stakeholders": crm_json.get("stakeholders", []),
        "client": crm_json.get("client", "Клиент")
    }
    return insights

def add_notes_to_document(text: str, insights: dict) -> str:
    """Добавляет примечания к каждому абзацу"""
    paragraphs = text.split('\n\n')
    annotated = []
    
    for para in paragraphs:
        note = generate_note(para.lower(), insights)
        annotated.append(f"{para}\n\n📝 **Примечание:** {note}")
    
    return '\n\n'.join(annotated)

def generate_note(paragraph: str, insights: dict) -> str:
    """Генерирует примечание для абзаца"""
    if "tco" in paragraph:
        return f"TCO упоминалось {insights['mentions']['TCO']} раз(а) в транскриптах"
    if "логисти" in paragraph:
        return "Ключевая боль клиента: дорогая логистика"
    if "окупаемост" in paragraph:
        return "Клиент фокусируется на сроке окупаемости"
    if insights['stakeholders']:
        return f"Адаптировано под {insights['stakeholders'][0]['name']} ({insights['stakeholders'][0]['role']})"
    return "На основе анализа истории общения"

def analyze_history(transcript_text: str, crm_json: dict) -> str:
    # 1. Извлечение инсайтов
    insights = extract_insights(transcript_text, crm_json)
    
    # 2. Генерация документа
    prompt = f"""
Ты финансовый аналитик.
Сгенерируй структурированный бизнес-кейс для CFO.

Формат:
- Введение  
- Ключевые стейкхолдеры
- Болевые точки
- Финансовые риски
- Вывод

Транскрипт:
{transcript_text}

CRM:
{json.dumps(crm_json, ensure_ascii=False, indent=2)}
"""

    response = requests.post(
        OLLAMA_URL,
        json={"model": MODEL, "prompt": prompt, "stream": False},
        timeout=300
    )
    response.raise_for_status()
    
    # 3. Добавление примечаний
    raw_text = response.json()["response"]
    return add_notes_to_document(raw_text, insights)
