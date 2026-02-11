import sys
import threading
import pytest

from error_guard.handler import (
    global_exception_handler,
    thread_exception_handler,
)


# ----------------------------
# Test 1: Notifier gets called
# ----------------------------
def test_global_exception_calls_notifier(monkeypatch):
    called = {}

    def fake_send(event):
        called["was_called"] = True
        called["event"] = event

    # Patch the notifier inside handler module
    monkeypatch.setattr(
        "error_guard.handler.send_error_email",
        fake_send
    )

    try:
        1 / 0
    except Exception as e:
        global_exception_handler(type(e), e, e.__traceback__)

    assert called.get("was_called") is True
    assert called["event"]["exception_type"] == "ZeroDivisionError"


# ---------------------------------------
# Test 2: KeyboardInterrupt is ignored
# ---------------------------------------
def test_keyboard_interrupt_passes_through(monkeypatch):
    original_hook = sys.__excepthook__

    called = {}

    def fake_original_hook(exc_type, exc_value, exc_traceback):
        called["called"] = True

    monkeypatch.setattr(sys, "__excepthook__", fake_original_hook)

    global_exception_handler(
        KeyboardInterrupt,
        KeyboardInterrupt(),
        None
    )

    assert called.get("called") is True


# ---------------------------------------
# Test 3: Thread exception handler works
# ---------------------------------------
def test_thread_exception_handler(monkeypatch):
    called = {}

    def fake_send(event):
        called["was_called"] = True

    monkeypatch.setattr(
        "error_guard.handler.send_error_email",
        fake_send
    )

    class DummyArgs:
        exc_type = ZeroDivisionError
        exc_value = ZeroDivisionError("division by zero")
        exc_traceback = None

    thread_exception_handler(DummyArgs())

    assert called.get("was_called") is True
