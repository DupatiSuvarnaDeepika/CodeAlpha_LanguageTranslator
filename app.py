import streamlit as st
from deep_translator import GoogleTranslator

st.title("🌍 AI Language Translator")

text = st.text_area("Enter Text")

languages = {
    "Telugu": "te",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de"
}

lang_name = st.selectbox("Select Language", list(languages.keys()))

if st.button("Translate"):
    if text:
        translated = GoogleTranslator(
            source="auto",
            target=languages[lang_name]
        ).translate(text)

        st.success(translated)
    else:
        st.warning("Please enter text!")