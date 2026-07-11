# Lösungsschlüssel: buggy-taskapi

Vier eingebaute Bugs, jeweils mit Fundstelle, Ursache und erwartetem Fix.
Alle vier sorgen für fehlschlagende Tests in `tests/test_tasks.py`.

## 1. Falscher Vergleich beim Filtern nach `completed`

- **Datei/Zeile:** `app.py`, `list_tasks()`, Zeile mit
  `result = [t for t in result if t["completed"] == completed_param]`
- **Ursache:** `completed_param` ist ein String aus der Query (`"true"`/`"false"`),
  wird aber direkt mit dem Boolean `task["completed"]` verglichen. Der
  Vergleich ist nie wahr, der Filter liefert daher immer eine leere Liste.
- **Fix:** String in Boolean konvertieren, z.B.
  `completed = completed_param.lower() == "true"` und dann
  `t["completed"] == completed` vergleichen.
- **Zugehöriger Test:** `test_filter_by_completed_true`

## 2. Mutable Default Argument bei `create_task`

- **Datei/Zeile:** `app.py`, `def create_task(tags=[])`
- **Ursache:** Klassischer Python-Fallstrick: Der Default-Wert `[]` wird
  einmalig beim Definieren der Funktion erzeugt und danach über alle
  Aufrufe hinweg wiederverwendet. Da `tags.extend(...)` das Objekt
  in-place verändert, sammeln sich Tags aus früheren Requests in
  späteren Tasks an, die selbst keine Tags übergeben.
- **Fix:** Kein mutable Default verwenden, stattdessen z.B.
  `tags = list(data.get("tags", []))` innerhalb der Funktion neu anlegen.
- **Zugehöriger Test:** `test_create_task_tags_are_isolated_per_task`

## 3. Off-by-one/falsches Slicing bei der Pagination

- **Datei/Zeile:** `app.py`, `list_tasks()`, Zeile
  `result = result[offset:limit]`
- **Ursache:** `limit` wird als Slice-Endindex statt als Fenstergröße
  verwendet. Bei `offset=5&limit=10` erwartet man 10 Einträge ab Index 5,
  tatsächlich liefert `result[5:10]` aber nur 5 Einträge (Index 5 bis 9).
- **Fix:** `result = result[offset:offset + limit]`
- **Zugehöriger Test:** `test_pagination_returns_correct_window`

## 4. Division durch Null in `/tasks/stats`

- **Datei/Zeile:** `app.py`, `stats()`, Zeile
  `completion_rate = completed_count / len(tasks) * 100`
- **Ursache:** Bei leerer Task-Liste ist `len(tasks) == 0`, was eine
  `ZeroDivisionError` auslöst (HTTP 500 statt sinnvoller Antwort).
- **Fix:** Division nur ausführen, wenn `tasks` nicht leer ist, sonst
  `completion_rate = 0` setzen.
- **Zugehöriger Test:** `test_stats_with_no_tasks_does_not_error`
