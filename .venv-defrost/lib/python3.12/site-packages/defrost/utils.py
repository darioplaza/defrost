from datetime import datetime, UTC

def log(message):
    timestamp = datetime.now(UTC).isoformat()
    print(f"[{timestamp}] {message}")
    with open("logs/defrost.log", "a") as f:
        f.write(f"[{timestamp}] {message}\n")