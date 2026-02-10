```markdown
# AI Document Platform — GENAI-14

**ИИ-платформа для генерации персонализированных B2B бизнес-кейсов на основе анализа истории общения с клиентом**

[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![spaCy](https://img.shields.io/badge/spaCy-09A3D5?style=for-the-badge&logo=spacy&logoColor=white)](https://spacy.io)
[![Ollama](https://img.shields.io/badge/Ollama-0F2B46?style=for-the-badge&logo=ollama&logoColor=white)](https://ollama.com)

## 🎯 Проблема, которую решаем

**B2B продажи = 250 дней цикла + 80% сделок замирают** из-за отсутствия персонализированных материалов. Продавцы тратят 2-3 дня на Word/PPT вместо продаж.

## 🚀 Возможности прототипа

- **Анализ транскриптов** звонков + CRM данных (spaCy NER)
- **Персонализация** — использует термины клиента (TCO, логистика, окупаемость)
- **Генерация бизнес-кейсов** для CFO с примечаниями к каждому абзацу
- **Ollama Qwen2.5** — настоящая LLM генерация
- **DOCX экспорт** — готовый документ для отправки клиенту

## 📱 Демо

![Демо GIF](demo.gif)

## 🛠️ Быстрый старт

### Предварительные требования
```bash
# Ollama (локальная LLM)
# 1. https://ollama.com/download → Windows exe
# 2. ollama pull qwen2.5:3b
# 3. ollama serve (оставить запущенным)
```

### Установка и запуск
```bash
git clone https://github.com/YOUR_USERNAME/AI-Document-Platform
cd AI-Document-Platform

# Создать окружение (рекомендуется)
conda create -n genai python=3.11
conda activate genai

pip install -r requirements.txt
streamlit run app/main.py
```

## 🎮 Использование

1. **Загрузите** `data/transcript.txt` + `data/crm.json`
2. **Нажмите** "Проанализировать и сгенерировать" 
3. **Получите** бизнес-кейс CFO + 📝 примечания
4. **Скачайте** готовый DOCX

## 📊 Результат работы

```
Стейкхолдеров: 2 (Иван Петров CFO, Демид Бабиков IT)
TCO упоминаний: 4 раза
Сделка: $1.5млн (65% вероятность)

[Профессиональный бизнес-кейс с терминами клиента]
📝 Примечание: "TCO упоминалось 4 раза в переписке"
```

## 🏗️ Архитектура

```
Транскрипты + CRM → spaCy NER → Ollama Qwen2.5 → DOCX + Примечания
             ↓
[Метрики: стейкхолдеры, боли, TCO count]
```

## 💻 Технологии

| Компонент | Технология |
|-----------|------------|
| UI | Streamlit |
| NLP Анализ | spaCy `ru_core_news_sm` |
| LLM | Ollama Qwen2.5:3B |
| Документы | python-docx |
| Метрики | Streamlit Metrics |

## 📈 Дорожная карта

```
✅ V1.0 MVP (6 часов разработки)
🔄 V2.0 RAG + ChromaDB (поиск кейсов)
🔄 V3.0 CRM API интеграция
🔄 V4.0 Мультипользователи + коллаборация
```

## 🎓 Покрытие требований GENAI-14

| Требование | Статус |
|------------|--------|
| Анализ транскриптов | ✅ |
| Генерация бизнес-кейса | ✅ |
| Использование терминов клиента | ✅ |
| Система примечаний | ✅ |

## 👨‍💻 Автор

**Твоё ФИО**  
ML/NLP разработчик  
[Твой GitHub] | [Твой email]

## 📄 Лицензия

MIT License — используй свободно!
```