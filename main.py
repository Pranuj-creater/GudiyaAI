import os
import subprocess
import time
from logic import get_gudiya_response, run_command
from tts_handler import speak_gtts

# TTS Configuration
TTS_LANG = "hi"

def speak(text):
    print(f"Gudiya: {text}")
    speak_gtts(text, lang=TTS_LANG)

def listen():
    if subprocess.run("command -v termux-speech-to-text", shell=True, capture_output=True).returncode == 0:
        print("Listening... (Tap the mic if prompt appears)")
        text = run_command("termux-speech-to-text")
        if text:
            print(f"User said: {text}")
            return text.lower()
    else:
        return input("User: ").lower()
    return ""

def main():
    speak("Namaste! Main Gudiya hoon. Main aapki kya madad kar sakti hoon?")
    
    while True:
        # Small pause before listening again
        time.sleep(0.5)
        text = listen()
        if not text:
            continue
        
        if any(word in text for word in ["alvida", "exit", "goodbye", "bye", "band karo"]):
            speak("Alvida! Phir milenge.")
            break
            
        response = get_gudiya_response(text)
        speak(response)

if __name__ == "__main__":
    main()
