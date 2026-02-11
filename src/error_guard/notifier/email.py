def send_error_email(event):
    print("\n🚨 ERROR EVENT CAPTURED")
    for key, value in event.items():
        print(f"{key}: {value}")
