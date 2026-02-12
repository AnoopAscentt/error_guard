import traceback
import json
from .metadata import get_metadata


def build_error_event(exc_type, exc_value, exc_traceback):
    metadata = get_metadata()

    error_details = {
        "exception_type": exc_type.__name__,
        "exception_message": str(exc_value),
        "stacktrace": "".join(
            traceback.format_exception(exc_type, exc_value, exc_traceback)
        ),
    }

    event = {
        "metadata": metadata,
        "error": error_details,
    }

    return event


def format_event_as_json(event):
    return json.dumps(event, indent=4)
