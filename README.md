# BlockBridge

**A Cloud-Based Team Dependency and Blocker Tracking System**

BlockBridge is a lightweight web application designed to help student project teams and small office teams manage blockers, track dependencies and monitor work progress in one place.

It provides a central dashboard where team members can create blockers, assign responsibility, update progress and view notifications when blockers are resolved.

## 1. Problem Statement

Team projects often involve tasks that depend on other tasks or team members. When a task is delayed or a dependency is unresolved, the entire team's progress can be affected.

Without a central tracking system, blockers may be overlooked, responsibilities may become unclear and important updates may be missed.

BlockBridge addresses this problem by providing a shared platform for recording blockers, assigning responsibility and tracking their status.

## 2. Features

- **Create blockers:** Record a blocker with a title and description.
- **Assign responsibility:** Specify the requester and the teammate responsible for resolving the blocker.
- **Track progress:** Update blocker status between Open, In Progress and Resolved.
- **Dashboard:** View blocker counts by status.
- **Notifications:** Generate notifications when blockers are resolved.
- **Persistent storage:** Store blocker and notification records using SQLite.
- **Health endpoint:** Provide an API endpoint for application health checks.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, FastAPI |
| Database | SQLite |
| API | REST API |
| Containerization | Docker |
| Container orchestration | Kubernetes |
| Cloud configuration | Google Cloud deployment configuration |

## 4. System Architecture

The application follows a simple frontend-backend-database architecture.

1. Users interact with the BlockBridge web interface.
2. The frontend sends HTTP requests to the FastAPI backend.
3. The backend processes blocker and notification operations.
4. SQLite stores blocker and notification records.
5. Docker packages the application and its dependencies into a container.
6. Kubernetes configuration defines the application deployment, service and persistent storage.

### Architecture Overview

```text
              Team Members
                    |
                    v
          HTML / CSS / JavaScript
                    |
                    v
              FastAPI Backend
                    |
                    v
                SQLite DB
                    |
                    v
          Persistent Data Storage

       Docker Container
              |
              v
       Kubernetes Deployment
              |
        ----------------
        |              |
   Application      Persistent
     Service         Volume
```

## 5. Running the Application Locally

### Prerequisites

- Python 3.12 or compatible version
- Git
- PowerShell or another terminal

### Step 1: Clone the repository

```powershell
git clone https://github.com/jaclyngrace123/BlockBridge.git
cd BlockBridge
```

### Step 2: Create a virtual environment

```powershell
py -m venv .venv
```

### Step 3: Install dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
```

### Step 4: Start the application

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --reload
```

### Step 5: Open the application

Visit:

- Application: http://127.0.0.1:8000
- API documentation: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/api/health

The local SQLite database is stored at `data/blockbridge.db` by default.

## 6. Running with Docker

### Prerequisites

- Docker Desktop
- Docker Compose

### Start the application

```powershell
docker compose up --build -d
```

The application is configured to be available at:

http://127.0.0.1:8001

### Stop the application

```powershell
docker compose down
```

The Docker Compose configuration uses a named volume called `blockbridge_data` to persist database data separately from the application container.

The local Python database and Docker database are separate.

## 7. Kubernetes Deployment

The Kubernetes configuration is located at:

`k8s/blockbridge.yaml`

It defines three Kubernetes resources:

- **PersistentVolumeClaim:** Requests 1 GiB of persistent storage.
- **Deployment:** Runs one BlockBridge application replica.
- **Service:** Exposes the application internally using a ClusterIP service.

The application container uses the image `blockbridge:local`.

The database path is configured as `/data/blockbridge.db`, with persistent storage mounted at `/data`.

A readiness probe checks the `/api/health` endpoint to determine whether the application is ready.

### Deployment evidence

A Kubernetes status snapshot was captured during testing and recorded the following:

- BlockBridge pod status: Running
- Ready containers: 1/1
- Container restarts: 0
- Persistent volume claim: Bound
- Storage capacity: 1 GiB

This is historical deployment evidence, not a guarantee that the cluster is currently running.

## 8. Google Cloud Configuration

The repository includes `compose.cloud.yaml`, which provides a Docker Compose override for mapping host port 80 to application port 8000.

This configuration supports a potential cloud VM deployment.

The configuration file alone does not establish that a Google Cloud VM or publicly accessible application has been deployed.

## 9. Security and Limitations

BlockBridge is currently an academic demonstration project.

Known limitations include:

- User authentication is not implemented.
- Role-based access control is not implemented.
- HTTPS and production access controls require additional configuration.
- The current Kubernetes configuration uses a single application replica.
- SQLite is suitable for this small demonstration but may become a limitation under concurrent workloads.
- Managed event-driven messaging and production-scale infrastructure require further development.

The application should not be exposed publicly without appropriate authentication, HTTPS and access controls.

## 10. Project Status and Future Improvements

Potential future improvements include:

- User registration and authentication.
- Role-based access control.
- Priority levels for blockers.
- Improved notification delivery.
- Managed messaging or event-driven services.
- Production cloud deployment.
- Automated testing and CI/CD integration.
- Cloud cost estimation and monitoring.
- Improved scalability and high availability.

## 11. Team Contributions

| Team Member | Responsibilities |
|---|---|
| Jaclyn Christy | Frontend development, user interface improvements, form validation, quality assurance, documentation and presentation preparation |
| Minha | Backend development, Docker integration, Kubernetes configuration and cloud infrastructure work |

## 12. Project Log

- **16 November 2026:** Initial application MVP created with blocker management, status tracking, SQLite persistence, notifications and Docker setup.
- **18 November 2026:** Frontend whitespace validation improved and tested. Kubernetes deployment configuration and Google Cloud configuration reviewed.

---

**BlockBridge — Making team dependencies and blockers easier to manage.**