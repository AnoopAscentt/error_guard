# Error Guard

Error Guard is an internal Python library that provides:

- Global unhandled exception capture
- Thread-level exception capture (Python 3.8+)
- Email notification support
- Swallowed exception detection (build enforcement)

---

## 📦 Installation (Local Development)

From project root:

```bash
pip install -e .
-------------------------------------------------
-------------------------------------------------
Import the library once in your application entry point:

import error_guard

-------------------------------------------------
-------------------------------------------------
Thread Exception Handling

Thread exceptions are automatically captured using:

sys.excepthook

threading.excepthook

No additional setup required.

-------------------------------------------------
-------------------------------------------------
Swallowed Exception Detection

This project includes a detection script that blocks generic exceptions like:

try:
    ...
except Exception:
    pass

If a generic exception:

does NOT re-raise (raise)

does NOT notify (notify())

The build will fail.

-----------------------------------------------
-----------------------------------------------

Run manually:
python detect_swallowed_exceptions.py

-----------------------------------------------
Pre-commit setup:
pip install pre-commit
pre-commit install

-----------------------------------------------
Running Tests
pytest

-----------------------------------------------
🔐 Internal Use

This package is intended for internal use within organization projects.


---

# ✅ After Saving README.md

In VS Code terminal:

```powershell
git add README.md
git commit -m "Updated README with usage instructions"
git push

------------------------------------------------
🟢 What NOT To Do

Do NOT edit directly on GitHub unless:

You forgot something small

You’re making quick documentation change

For real development → always update locally.