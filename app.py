print("Welcome to the Ultimate Task Manager")

def get_system_status():
    return "System is up and running."

def send_notification(message):
    # We will purposefully edit the same line later to cause a conflict
    print(f"ALERT: {message}")