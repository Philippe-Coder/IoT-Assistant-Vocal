from core.commands import listen_and_execute
from utils.logger import log_action

if __name__ == "__main__":
    print("[+] Assistant vocal IoT démarré (Ctrl+C pour quitter)")
    while True:
        try:
            listen_and_execute()
        except KeyboardInterrupt:
            log_action("Arrêt manuel", "system")
            break