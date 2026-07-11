# buggy-taskapi

Kleine Flask-Task-API mit vier eingebauten Bugs – gedacht als Übung, um
Claude Code (oder dich selbst) die Bugs anhand einer fehlschlagenden
Testsuite finden und fixen zu lassen.

## Setup

```bash
cd buggy-taskapi
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Starten

```bash
python app.py
```

Läuft auf `http://localhost:5000`. Endpunkte: `GET/POST /tasks`,
`PUT/DELETE /tasks/<id>`, `GET /tasks/stats`.

## Tests

```bash
python -m pytest tests/ -v
```

Die Test-Suite beschreibt das erwartete Verhalten der API. Im aktuellen
Stand schlagen alle vier Tests fehl – das ist beabsichtigt. Aufgabe für
die Übung: die Bugs finden und fixen lassen, bis alle Tests grün sind.

Die Lösung mit Beschreibung der einzelnen Bugs liegt in `solution/BUGS.md`
(erst nach der Übung nachlesen).
