import sys
import threading
import traceback
from .formatter import build_error_event
from .notifier.email import send_error_email


def global_exception_handler(exc_type, exc_value, exc_traceback):
    if issubclass(exc_type, KeyboardInterrupt):
        sys.__excepthook__(exc_type, exc_value, exc_traceback)
        return

    event = build_error_event(exc_type, exc_value, exc_traceback)
    send_error_email(event)


def thread_exception_handler(args):
    event = build_error_event(
        args.exc_type,
        args.exc_value,
        args.exc_traceback
    )
    send_error_email(event)


def register():
    sys.excepthook = global_exception_handler
    threading.excepthook = thread_exception_handler


"""def bad_code():
    try:
        1 / 0
    except Exception:
        pass"""