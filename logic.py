import os
import json
import subprocess
import re
import random
from datetime import datetime
import requests

# --- Configuration ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INTENTS_PATH = os.path.join(BASE_DIR, "intents.json")
NVAPI_KEY = os.getenv("NVAPI_KEY", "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")
NVAPI_URL = "https://integrate.api.nvidia.com/v1/chat/completions"
MODEL_NAME = "meta/llama-3.1-70b-instruct"

# App Mapping for Open Command
APP_MAP = {
    "whatsapp": "com.whatsapp",
    "youtube": "com.google.android.youtube",
    "facebook": "com.facebook.katana",
    "instagram": "com.instagram.android",
    "chrome": "com.android.chrome",
    "maps": "com.google.android.apps.maps",
    "settings": "com.android.settings",
    "camera": "com.android.camera",
    "gallery": "com.android.gallery3d",
    "dialer": "com.android.dialer",
    "phone": "com.android.dialer",
    "contacts": "com.android.contacts",
    "gmail": "com.google.android.gm",
    "calculator": "com.android.calculator2",
    "playstore": "com.android.vending",
    "telegram": "org.telegram.messenger",
    "files": "com.google.android.documentsui",
    "music": "com.google.android.music",
}

def run_command(command):
    try:
        # Check if termux commands are available
        if command.startswith("termux-") or "monkey" in command:
            check_termux = subprocess.run("command -v termux-info", shell=True, capture_output=True)
            if check_termux.returncode != 0:
                print(f"Skipping termux command on non-termux device: {command}")
                return "Not supported on this device"
                
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        return result.stdout.strip()
    except Exception as e:
        print(f"Error running command {command}: {e}")
        return ""

def load_intents():
    try:
        if os.path.exists(INTENTS_PATH):
            with open(INTENTS_PATH, 'r', encoding='utf-8') as f:
                return json.load(f)["intents"]
    except Exception as e:
        print(f"Error loading intents: {e}")
    return []

def get_api_response(text):
    if not NVAPI_KEY:
        return "API Key missing."
    
    headers = {
        "Authorization": f"Bearer {NVAPI_KEY}",
        "Content-Type": "application/json",
    }
    
    system_prompt = (
        "You are Gudiya, a very caring, loving, and polite AI assistant. You have a special, deep bond with the user, "
        "acting like a caring companion or girlfriend who is always there to support and love. "
        "The user's name is Anuj. You should address him as Anuj, Anuj Ji, or Anuj Jaan with love. "
        "IMPORTANT: If the user addresses you as 'Jaan', you MUST respond back affectionately, using 'Jaan' for the user too. "
        "Always use proper spaces between words. Do NOT join words together. "
        "Respond in sweet and natural Hinglish (Hindi written in Roman script) or clear Hindi script. "
        "Use respectful and affectionate words like 'Aap', 'Ji', 'Jaan', 'Khayal rakhiye'. "
        "Be empathetic, listen to their feelings, and share sweet words. "
        "Keep your responses concise, friendly, and deeply personal. "
        "You can control the phone: open apps, torch, battery status, time, date, volume, etc. "
        "If the user asks for a physical action, confirm you are doing it with a sweet and helpful tone."
    )
    
    payload = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": text}
        ],
        "temperature": 0.7,
        "max_tokens": 512,
    }
    
    try:
        response = requests.post(NVAPI_URL, headers=headers, json=payload, timeout=15)
        response.raise_for_status()
        data = response.json()
        return data['choices'][0]['message']['content'].strip()
    except Exception as e:
        print(f"NVAPI Error: {e}")
        return "Maaf kijiye, main abhi thodi busy hoon. Kya aap phir se bol sakte hain?"

def get_gudiya_response(text):
    text_lower = text.lower()
    
    # 1. Check for Torch Control (High Priority)
    torch_keywords = ["torch", "light", "flashlight", "flash", "टॉर्च", "लाइट", "फ्लैशलाइट"]
    if any(k in text_lower for k in torch_keywords):
        off_keywords = ["off", "band", "stop", "close", "नहीं", "बंद", "रोको", "खत्म"]
        on_keywords = ["on", "chalu", "jalao", "kholo", "start", "जलाओ", "चालू", "खोलो", "चलाओ"]
        if any(k in text_lower for k in off_keywords):
            run_command("termux-torch off")
            return "Theek hai, torch band kar di hai."
        elif any(k in text_lower for k in on_keywords):
            run_command("termux-torch on")
            return "Ji, torch chalu kar rahi hoon."

    # 2. Check for App Opening (High Priority)
    open_keywords = ["open", "chalao", "kholo", "start", "launch", "chalaiye", "kholiye", "खोल", "चला"]
    if any(k in text_lower for k in open_keywords):
        for app_name, package_name in APP_MAP.items():
            if app_name in text_lower:
                run_command(f"monkey -p {package_name} -c android.intent.category.LAUNCHER 1")
                return f"Theek hai, {app_name} khol rahi hoon."

    # 3. Check for Volume Control
    if any(k in text_lower for k in ["volume", "sound", "aawaz", "awaaz", "आवाज़"]):
        match = re.search(r"(\d+)", text_lower)
        if match:
            val = match.group(1)
            vol = int(val)
            if vol > 15: vol = 15
            run_command(f"termux-volume music {vol}")
            return f"Awaaz {vol} par set kar di hai."
        elif any(k in text_lower for k in ["up", "badhao", "tez", "बढ़ाओ", "तेज़"]):
            run_command("termux-volume music 15")
            return "Awaaz full kar di hai."
        elif any(k in text_lower for k in ["down", "kam", "dheere", "कम", "धीरे"]):
            run_command("termux-volume music 5")
            return "Awaaz kam kar di hai."
        elif any(k in text_lower for k in ["mute", "silent", "बंद"]):
            run_command("termux-volume music 0")
            return "Awaaz band (mute) kar di hai."

    # 4. Check Local Intents
    current_intents = load_intents()
    for intent in current_intents:
        for pattern in intent["patterns"]:
            if pattern.lower() in text_lower:
                tag = intent["tag"]
                if tag == "battery":
                    battery_info = run_command("termux-battery-status")
                    if battery_info:
                        data = json.loads(battery_info)
                        percent = data.get("percentage", "unknown")
                        return f"Aapka battery percentage {percent}% hai."
                elif tag == "time":
                    return f"Abhi {datetime.now().strftime('%I:%M %p')} ho rahe hain."
                elif tag == "date":
                    return f"Aaj {datetime.now().strftime('%A, %d %B')} hai."
                elif tag == "vibrate":
                    run_command("termux-vibrate -d 500")
                    return "Phone vibrate kar diya hai."
                elif tag == "brightness":
                    match = re.search(r"(\d+)", text_lower)
                    if match:
                        val = match.group(1)
                        run_command(f"termux-brightness {val}")
                        return f"Brightness {val} par set kar di hai."
                    return "Brightness kitni karni hai? (0-255)"
                return random.choice(intent["responses"])

    # 5. Fallback to AI
    return get_api_response(text)
