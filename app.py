import streamlit as st
import os
from groq import Groq
from audio_utils import record_until_silence
from stt import transcribe_audio
from tts import speak_text
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="AI Voice Agent", page_icon="🎙️")

st.title("🎙️ AI Voice Chat")
st.markdown("Click the **Talk** button and start speaking. The agent will respond after 3 seconds of silence.")

# Sidebar for API Keys
with st.sidebar:
    st.header("Settings")
    groq_api_key = os.environ.get("GROQ_API_KEY")

messages = [
    {
        "role": "system",
        "content": "You are a helpful and concise voice assistant. Keep responses short and natural for spoken conversation. Be as concise as possilble while answering the user."
    }
]


def get_groq_response(text, api_key, past_messages: list):
    client = Groq(api_key=api_key)
    messages = past_messages


    completion = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages
    )

    reply = completion.choices[0].message.content

    return reply


if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


if st.button("Talk", use_container_width=True):
    if not groq_api_key:
        st.error("Please provide Groq Api Key in environment via export GROQ_API_KEY = <your-key>")
    else:
        try:
            with st.status("Listening...", expanded=True) as status:
               
                audio_path = record_until_silence()
                status.update(label="Transcribing...", state="running")

                # SPEECH TO TEXT
                user_text = transcribe_audio(audio_path)

                if user_text.strip():
                    
                    st.session_state.messages.append({"role": "user", "content": user_text})
                    with st.chat_message("user"):
                        st.markdown(user_text)

                   
                    status.update(label="Thinking...", state="running")
                    ai_response = get_groq_response(user_text, groq_api_key, past_messages=st.session_state.messages)

                    # Add AI message to history
                    st.session_state.messages.append({"role": "assistant", "content": ai_response})
                    with st.chat_message("assistant"):
                        st.markdown(ai_response)

                    #  Text to Speech
                    status.update(label="Speaking...", state="running")
                    speak_text(ai_response)

                    status.update(label="Done!", state="complete")
    
                    os.remove(audio_path)
                else:
                    status.update(label="No speech detected.", state="error")
                    os.remove(audio_path)

        except Exception as e:
            st.error(f"An error occurred: {e}")

