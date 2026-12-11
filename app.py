
import streamlit as st
import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:1.5b"

st.set_page_config(page_title="Mein lokales LLM", page_icon="🤖")

st.title("Mein lokaler KI-Chat")
st.caption(f"Modell: {MODEL} | Lokal über Docker")

if "messages" not in st.session_state:
    st.session_state.messages = []

if st.button("Chat löschen"):
    st.session_state.messages = []
    st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

prompt = st.chat_input("Schreibe eine Nachricht ...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("LLM generiert Antwort ..."):
            try:
                response = requests.post(
                    OLLAMA_URL,
                    json={
                        "model": MODEL,
                        "messages": st.session_state.messages,
                        "stream": False
                    },
                    timeout=300
                )
                response.raise_for_status()

                answer = response.json()["message"]["content"]
                st.write(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except requests.RequestException as e:
                st.error(f"Verbindung fehlgeschlagen: {e}")
