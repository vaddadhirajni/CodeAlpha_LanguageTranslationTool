
import streamlit as st
import requests
import html
import io
from gtts import gTTS
from streamlit_mic_recorder import speech_to_text

# Page settings
st.set_page_config(
    page_title="AI Language Translator",
    page_icon="🌍",
    layout="centered"
)

# Supported languages
languages = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Arabic": "ar"
}

# Speech recognition language codes
speech_languages = {
    "English": "en-IN",
    "Telugu": "te-IN",
    "Hindi": "hi-IN",
    "Tamil": "ta-IN",
    "Kannada": "kn-IN",
    "Malayalam": "ml-IN",
    "French": "fr-FR",
    "Spanish": "es-ES",
    "German": "de-DE",
    "Japanese": "ja-JP",
    "Chinese": "zh-CN",
    "Arabic": "ar-SA"
}

# Session state
if "result" not in st.session_state:
    st.session_state.result = ""

if "audio" not in st.session_state:
    st.session_state.audio = None

if "result_language" not in st.session_state:
    st.session_state.result_language = None

if "input_text" not in st.session_state:
    st.session_state.input_text = ""


# Custom CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #eef2ff, #fdf2ff);
}

.main-title {
    text-align: center;
    color: #4936a8;
    font-size: 38px;
    font-weight: 800;
}

.subtitle {
    text-align: center;
    color: #666680;
    font-size: 16px;
    margin-bottom: 25px;
}

.section-title {
    color: #4936a8;
    font-size: 21px;
    font-weight: 700;
}

.stTextArea textarea {
    border: 2px solid #c9c4ed;
    border-radius: 12px;
    background-color: white;
}

.stButton button {
    background: linear-gradient(90deg, #5946c8, #8466e8);
    color: white;
    border: none;
    border-radius: 12px;
    font-weight: bold;
    min-height: 45px;
    width: 100%;
}

.footer {
    text-align: center;
    color: #777;
    font-size: 13px;
    padding: 15px;
}
</style>
""", unsafe_allow_html=True)


# Translation function
def translate_text(text, source, target):

    url = "https://api.mymemory.translated.net/get"

    params = {
        "q": text,
        "langpair": f"{source}|{target}"
    }

    response = requests.get(
        url,
        params=params,
        timeout=20
    )

    response.raise_for_status()

    data = response.json()

    if data.get("responseStatus") != 200:
        raise Exception("Translation service error")

    return html.unescape(
        data["responseData"]["translatedText"]
    )


# Text-to-Speech function
def generate_voice(text, language):

    audio_buffer = io.BytesIO()

    speech = gTTS(
        text=text,
        lang=language,
        slow=False
    )

    speech.write_to_fp(audio_buffer)

    audio_buffer.seek(0)

    return audio_buffer.getvalue()


# Header
st.markdown(
    '<div class="main-title">🌍 AI Language Translator</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Break language barriers with smart translation ✨</div>',
    unsafe_allow_html=True
)

st.divider()


# Language selection
st.markdown(
    '<div class="section-title">🌐 Choose Languages</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    source = st.selectbox(
        "Translate From",
        list(languages.keys())
    )

with col2:
    target = st.selectbox(
        "Translate To",
        list(languages.keys()),
        index=1
    )


# Voice input
st.divider()

st.markdown(
    '<div class="section-title">🎤 Voice Input</div>',
    unsafe_allow_html=True
)

st.write("Click the microphone button and speak in your selected source language.")

recognized_text = speech_to_text(
    language=speech_languages[source],
    start_prompt="🎤 Start Speaking",
    stop_prompt="⏹️ Stop Recording",
    just_once=True,
    use_container_width=True,
    key="voice_input"
)

# Put recognized speech into the text box
if recognized_text:
    st.session_state.input_text = recognized_text
    st.success("Voice converted into text successfully!")


# Text input
st.markdown(
    '<div class="section-title">📝 Enter Your Text</div>',
    unsafe_allow_html=True
)

input_text = st.text_area(
    "Write your sentence here",
    height=150,
    placeholder="Type here or use the microphone above...",
    key="input_text"
)


# Translate button
if st.button("✨ Translate Now", type="primary"):

    if not input_text.strip():

        st.warning("Please enter or speak some text.")

    elif source == target:

        st.warning("Please select different languages.")

    else:

        try:

            with st.spinner("Translating your text..."):

                result = translate_text(
                    input_text,
                    languages[source],
                    languages[target]
                )

                st.session_state.result = result
                st.session_state.result_language = languages[target]
                st.session_state.audio = None

        except Exception as error:

            st.error(f"Translation failed: {error}")


# Output section
st.divider()

st.markdown(
    '<div class="section-title">💬 Translation Result</div>',
    unsafe_allow_html=True
)

if st.session_state.result:

    st.text_area(
        "Translated Text",
        value=st.session_state.result,
        height=130,
        disabled=True
    )

    st.markdown("### 🔊 Voice Output")

    if st.button("🔊 Listen to Translation", key="voice_button"):

        try:

            with st.spinner("Generating voice..."):

                audio_data = generate_voice(
                    st.session_state.result,
                    st.session_state.result_language
                )

                st.session_state.audio = audio_data

        except Exception as error:

            st.session_state.audio = None
            st.error(f"Voice generation failed: {error}")

    if st.session_state.audio is not None:

        st.success("Voice generated successfully! Click play below.")

        st.audio(
            st.session_state.audio,
            format="audio/mp3"
        )

else:

    st.info("Your translated text will appear here.")


# Footer
st.markdown("""
<div class="footer">
    Made with ❤️ using Python and Streamlit
</div>
""", unsafe_allow_html=True)
