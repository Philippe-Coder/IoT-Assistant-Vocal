import speech_recognition as sr
from core.actions import wake_pc, shutdown_pc


def listen_and_execute():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n[?] Parlez maintenant...")
        audio = recognizer.listen(source, timeout=5)

    try:
        cmd = recognizer.recognize_google(audio, language="fr-FR").lower()
        print(f"[+] Commande reçue : {cmd}")
        if "allume" in cmd:
            wake_pc()
        elif "éteins" in cmd:
            shutdown_pc()
    except sr.UnknownValueError:
        print("[!] Commande incomprise")