# PartWitness
Help a stores planner explain why jobs are waiting even when alternative parts are allowed.

![Browser run](demo.png)

## Local setup
Python 3.12 and MySQL 8. Create an empty database with `CREATE DATABASE partwitness;`. Give a dedicated account CREATE, INSERT and SELECT on that database. Copy .env.example to .env and set DB_USER and DB_PASSWORD. Codes are case sensitive. Each job needs one unit. Use only previously approved alternatives.

```
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m unittest
python -m uvicorn main:app --port 8211
```
Open http://127.0.0.1:8211/ or /docs for Swagger. Tests insert synthetic reports. Dockerfile exposes 7860. The free demo container starts its own temporary MySQL instance. Reports disappear on restart. [Live demo](https://partwitness.onrender.com/) · [API](https://partwitness.onrender.com/docs). Verified form, JSON creation and MySQL retrieval on 18 December 2026.

## Architecture
```
Browser form or JSON → FastAPI validation → core.analyze → matching and simulations
                                           ↓
                                 report → MySQL → UUID lookup
```
Each unit is a separate vertex. For each job, assign searches compatible units. If one is occupied, try to move its owner before taking the slot. A seen set prevents loops. An unmatched job starts a search through compatible units and their owners. Every reachable unit must be occupied or we could increase coverage. Every reachable owner needs one such unit, plus the waiting jobs. This proves the deficit. Simulate one extra unit of each reachable code.

POST /runs with `{"data":"Stock A B\nPump A B\nValve A","ai":false}` returns id and report including “Jobs covered” = “2 of 2”. GET /runs/{id} returns that report. Each run stores a JSON snapshot, a random ID and creation time. No user accounts. Anyone with a report link can retrieve it. Use fictional data. Add authentication, quotas and retention before shared use.

## Local verification
Five unittest methods passed including real MySQL round-trip, form submission, invalid data and outage simulation. Edge submitted the example and checked horizontal fit at 390px. Covered 3 of 4 jobs versus 2 with first fit. Door and Panel share just one C. Adding either C or D raises coverage to four. One local HTTP request took 695 ms including client startup.

## Differentiation after testing
Compared with first fit, the sample demonstrates reassignment plus a countable shortage proof and tested repair choices. No multi-part kits, costs or priorities. Meaningful improvement over the tested baseline only. See [research notes](Research.md) and [interview guide](Interview.md).

