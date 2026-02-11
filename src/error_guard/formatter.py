import traceback
from .metadata import get_metadata


def build_error_event(exc_type, exc_value, exc_traceback):
    return {
        "exception_type": exc_type.__name__,
        "message": str(exc_value),
        "stacktrace": "".join(
            traceback.format_exception(exc_type, exc_value, exc_traceback)
        ),
        "metadata": get_metadata()
    }
