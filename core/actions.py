import subprocess
import yaml
from utils.logger import log_action

def wake_pc():
    with open("config/config.yaml") as f:
        mac = yaml.safe_load(f)["mac_address"]
    subprocess.run(["wakeonlan", mac], shell=True)
    log_action("Wake-on-LAN envoyé", "network")

def shutdown_pc():
    subprocess.run(["shutdown", "/s", "/t", "1"], shell=True)
    log_action("Extinction PC", "system")