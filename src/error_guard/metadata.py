import os
import socket


def get_metadata():
    return {
        "app": os.getenv("APP_NAME", "demo-app"),
        "env": os.getenv("ENVIRONMENT", "dev"),
        "host": socket.gethostname(),
        "pid": os.getpid(),
    }
