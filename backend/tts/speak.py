from gtts import gTTS
import os

def text_to_speech(text: str, lang: str = "ml", output_path: str = "response.mp3") -> str:
    tts = gTTS(text=text, lang=lang, slow=False)
    tts.save(output_path)
    return output_path
