import io
import json
import streamlit as st
from docx import Document

from analyzer import analyze_history

st.set_page_config(page_title="AI Document Platform", layout="wide", initial_sidebar_state="expanded")

# Инициализация session_state
if 'result' not in st.session_state:
    st.session_state.result = ""
if 'success' not in st.session_state:
    st.session_state.success = False
if 'transcript' not in st.session_state:
    st.session_state.transcript = ""
if 'crm_data' not in st.session_state:
    st.session_state.crm_data = {}

# Header
st.title("AI Document Platform")
st.markdown("**Анализирует историю общения → генерирует персонализированный бизнес-кейс → добавляет примечания**")

# Layout
col1, col2 = st.columns([1, 3])

with col1:
    st.header("Данные сделки")
    
    # Метрики (только если есть данные)
    if st.session_state.success:
        stakeholders = st.session_state.crm_data.get('stakeholders', [])
        tco_count = st.session_state.transcript.lower().count('tco')
        st.metric("Стейкхолдеров", len(stakeholders))
        st.metric("Упоминаний TCO", tco_count)
    
    transcript_file = st.file_uploader("Транскрипт звонков", type=["txt"])
    crm_file = st.file_uploader("CRM данные", type=["json"])
    
    if st.button("Проанализировать и сгенерировать", type="primary"):
        if transcript_file and crm_file:
            # ЧИТАЕМ ФАЙЛЫ ОДИН РАЗ
            transcript_text = transcript_file.read().decode("utf-8")
            crm_data = json.loads(crm_file.read().decode("utf-8"))
            
            # СОХРАНЯЕМ В SESSION_STATE
            st.session_state.transcript = transcript_text
            st.session_state.crm_data = crm_data
            
            with st.spinner("Генерирую бизнес-кейс..."):
                result_text = analyze_history(transcript_text, crm_data)
            
            st.session_state.result = result_text
            st.session_state.success = True
            
            st.rerun()  # Обновить страницу
        else:
            st.error("Загрузите оба файла!")

with col2:
    if st.session_state.success:
        st.header("Бизнес-кейс для CFO")
        st.markdown(st.session_state.result)
        
        # ИСПРАВЛЕННЫЙ DOCX
        doc = Document()
        doc.add_heading("Бизнес-кейс для CFO", level=1)
        
        # БЕЗОПАСНОЕ ПОЛУЧЕНИЕ КЛИЕНТА
        client_name = st.session_state.crm_data.get('company', 'Клиент')
        doc.add_paragraph(f"Клиент: {client_name}")
        
        # Правильное разбиение абзацев (убираем примечания из DOCX)
        for block in st.session_state.result.split('\n\n'):
            if block.strip() and not block.startswith('📝'):
                doc.add_paragraph(block.strip())
        
        doc_bytes = io.BytesIO()
        doc.save(doc_bytes)
        doc_bytes.seek(0)
        
        st.download_button(
            label="Скачать DOCX",
            data=doc_bytes.getvalue(),
            file_name="business_case.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )
    else:
        st.info("Загрузите файлы и нажмите 'Проанализировать'")

# Footer
st.markdown("---")
col1, col2, col3 = st.columns(3)
col1.metric("Текущий этап", "MVP готов")
col2.metric("Время разработки", "6 часов")
col3.metric("Следующий шаг", "RAG + CRM API")
