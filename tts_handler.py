import os
import requests
import uuid
import subprocess
import time

# --- Configuration for Murf ---
MURF_API_KEY = "ap2_b524d841-2411-4384-87ba-52ac62294c79" 
MURF_VOICE_ID = "hi-IN-Ayushi" # More reliable Hindi Female Voice
MURF_URL = "https://api.murf.ai/v1/speech/generate"

def cleanup_old_files():
    try:
        directory = os.path.dirname(os.path.abspath(__file__))
        now = time.time()
        for f in os.listdir(directory):
            if f.startswith("speech_") and f.endswith(".mp3"):
                file_path = os.path.join(directory, f)
                if os.path.getmtime(file_path) < (now - 600):
                    os.remove(file_path)
    except Exception:
        pass

def speak_murf(text):
    if not text:
        return
        
    # Stop any current playback
    subprocess.run(["termux-media-player", "stop"], stderr=subprocess.DEVNULL)
    
    try:
        headers = {
            "Content-Type": "application/json",
            "api-key": MURF_API_KEY
        }
        
        payload = {
            "voiceId": MURF_VOICE_ID,
            "text": text,
            "format": "MP3",
            "sampleRate": 24000
        }

        print(f"Generating Murf audio for Gudiya...")
        response = requests.post(MURF_URL, headers=headers, json=payload, timeout=15)
        
        if response.status_code == 200:
            audio_url = response.json().get("audioFile")
            
            # Unique filename
            filename = f"speech_{uuid.uuid4().hex}.mp3"
            filepath = os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)
            
            # Download audio
            audio_data = requests.get(audio_url).content
            with open(filepath, "wb") as f:
                f.write(audio_data)
            
            # Play using termux-media-player
            print(f"Playing Murf voice: {filename}")
            subprocess.run(["termux-media-player", "play", filepath])
            cleanup_old_files()
        else:
            print(f"Murf API error ({response.status_code}): {response.text}")
            # Fallback if Murf fails
            subprocess.run(f"termux-tts-speak -l hi \"{text}\"", shell=True)

    except Exception as e:
        print(f"Murf Error: {e}")
        # Final fallback
        subprocess.run(f"termux-tts-speak -l hi \"{text}\"", shell=True)

# Main entry point for Gudiya
def speak_gtts(text, lang='hi'):
    speak_murf(text)
