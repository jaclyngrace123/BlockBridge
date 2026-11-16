# BlockBridge

A lightweight dependency and blocker tracker for student project teams.

## Run locally

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --reload
```
Open http://127.0.0.1:8000 (API docs at /docs).

## Run with Docker

```powershell
docker compose up --build -d
```
The SQLite database is stored in a named Docker volume, not inside the image. Local and Docker databases are separate.

## Cloud computing requirements still to complete
- Cloud VM, network and firewall
- Kubernetes or managed container orchestration
- Managed queue or other managed event-driven service
- Security and 100/10,000-user cost estimates

## Project log
- 2026-11-16: Created MVP: create blockers, update status, persistent SQLite, resolution notifications, Docker setup.

## Contributions
- Member 1: frontend, UX, integration (update with actual work)
- Member 2: backend, Docker, infrastructure (update with actual work)

## Security limitations
Demo only: no authentication or role-based access. Do not expose this prototype publicly without adding authentication, HTTPS, and access controls.
