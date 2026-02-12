import os
import socket
import platform
import sys
import time
import uuid


def _get_memory_usage():
    try:
        # Import inside function (safe for Windows)
        import resource
        usage = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        return round(usage / 1024, 2)
    except (ImportError, AttributeError, OSError):
        return None


def _is_running_in_docker():
    try:
        return os.path.exists("/.dockerenv")
    except OSError:
        return False


def _auto_detect_app_name():
    try:
        return os.path.basename(sys.argv[0]) or "unknown-app"
    except (AttributeError, OSError):
        return "unknown-app"


def get_metadata():
    return {
        "event_id": str(uuid.uuid4()),
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "app": os.getenv("APP_NAME", _auto_detect_app_name()),
        "env": os.getenv("ENVIRONMENT", "dev"),
        "host": socket.gethostname(),
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "pid": os.getpid(),
        "memory_mb": _get_memory_usage(),
        "in_docker": _is_running_in_docker(),
    }
