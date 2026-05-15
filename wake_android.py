import webbrowser
import time


def wake_android():
    teamviewer_id = "381081405"  # ← Remplacez par VOTRE ID
    teamviewer_url = f"teamviewer://remote-control?deviceid={teamviewer_id}"

    print(f"Tentative de connexion à l'appareil {teamviewer_id}...")
    webbrowser.open(teamviewer_url)
    time.sleep(5)  # Pause pour laisser TeamViewer s'ouvrir


if __name__ == "__main__":
    wake_android()