import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv
from google.api_core import exceptions

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("chave API não encontrada! verifique o arquivo .env")
    st.stop()

genai.configure(api_key=api_key)

# modelo
model = genai.GenerativeModel("gemini-2.0-flash")

st.write("### ChatBot com IA")

# session_state = memória do streamlit
if "lista_mensagens" not in st.session_state:
    st.session_state["lista_mensagens"] = []

# cria chat com histórico
if "chat" not in st.session_state:
    st.session_state["chat"] = model.start_chat(history=[])

# exibir histórico de mensagens
for mensagem in st.session_state["lista_mensagens"]:
    role = mensagem["role"]
    content = mensagem["content"]
    st.chat_message(role).write(content)

mensagem_usuario = st.chat_input("Escreva sua mensagem aqui")

if mensagem_usuario:
    st.chat_message("user").write(mensagem_usuario)
    st.session_state["lista_mensagens"].append({"role": "user", "content": mensagem_usuario})

    try:
        # tenta enviar a mensagem
        resposta_modelo = st.session_state["chat"].send_message(mensagem_usuario)
        resposta_ia = resposta_modelo.text

        st.chat_message("assistant").write(resposta_ia)
        st.session_state["lista_mensagens"].append({"role": "assistant", "content": resposta_ia})

    except exceptions.ResourceExhausted as e:
        st.error("O limite de mensagens foi atingido. Aguarde 30 segundos e tente enviar novamente.")
        # opcional: printar no terminal para você acompanhar
        print(f"erro de quota: {e}")
        
    except Exception as e:
        st.error(f"ocorreu um erro inesperado: {e}")