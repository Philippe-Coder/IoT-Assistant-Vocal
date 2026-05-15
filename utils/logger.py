from datetime import datetime

def log_action(action: str, category: str):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] [{category.upper()}] {action}\n"
    with open("iot_commands.log", "a") as f:
        f.write(log_entry)
    print(log_entry.strip())