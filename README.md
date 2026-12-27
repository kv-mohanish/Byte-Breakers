# Byte Breakers
A local Flask practice quiz demonstrating server-side validation, Jinja templates, and browser-based answer submission. The original proctoring mockup always reported successful identity verification and captured webcam images; this version removes that misleading verification and unnecessary data collection. It does not enforce browser behavior or implement secure exams, authentication, or persistence.

```sh
python -m venv .venv
# Activate the environment
pip install -r requirements.txt
python app.py
python -m unittest discover -s tests
```

Open http://127.0.0.1:5000 in your browser. Use the standard requirements.txt file (the legacy requirement.txt filename is kept for compatibility). Existing tracked virtual environment/upload files are legacy artifacts, not used by this app; do not commit additional data or generated dependencies.
