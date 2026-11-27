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
| Container orchestration | Docker Compose for the live app; Kubernetes tested locally |
| Cloud platform | Google Cloud Compute Engine VM |
| Messaging test | Google Cloud Pub/Sub (standalone test; not integrated into the live app) |

## 4. System Architecture

The live BlockBridge application follows a frontend-backend-database architecture.

1. Users interact with the BlockBridge web interface in a browser.
2. The frontend sends HTTP requests to the FastAPI backend.
3. FastAPI processes blocker and notification operations.
4. SQLite stores blocker and notification records.
5. Docker packages the application and its dependencies into a container, which runs on a Google Compute Engine VM using Docker Compose.
6. A Docker named volume stores the database file separately from the container so the data persists across container restarts or rebuilds.

We also tested Kubernetes locally to explore application deployment and persistent storage. This was separate from the live cloud deployment.

### Architecture Overview


![BlockBridge architecture](architecture%20overview.png)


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

This was a local Kubernetes test, not the live cloud deployment. The live application runs on a Google Compute Engine VM using Docker Compose. We also tested Nginx separately in Kubernetes.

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

The live BlockBridge application is deployed on a Google Compute Engine VM using Docker Compose.

The cloud deployment maps VM host port 80 to port 8000 inside the application container. FastAPI serves the application and its API.

The application uses SQLite, with its database stored on a Docker named volume. The live deployment uses a single VM and does not currently have a load balancer or multi-zone redundancy.

The repository includes `compose.cloud.yaml`, which configures the cloud port mapping.

## 9. Standalone Pub/Sub Test

We tested Google Cloud Pub/Sub separately from the live BlockBridge application. We published a sample `blocker.created` event to the `blockbridge-events` topic, pulled it through the `blockbridge-events-sub` subscription, and acknowledged it.

This test demonstrated basic message publishing and receiving. Pub/Sub is not currently integrated into the live FastAPI application.

## 10. Security and Limitations

BlockBridge is currently an academic demonstration project.

Known limitations include:

- User authentication is not implemented.
- Role-based access control is not implemented.
- HTTPS and production access controls require additional configuration.
- The local Kubernetes test configuration uses a single BlockBridge application replica.
- SQLite is suitable for this small demonstration but may become a limitation under concurrent workloads.
- Managed event-driven messaging and production-scale infrastructure require further development.

The application should not be exposed publicly without appropriate authentication, HTTPS and access controls.

## 11. Project Status and Future Improvements

Potential future improvements include:

- User registration and authentication.
- Role-based access control.
- Priority levels for blockers.
- Improved notification delivery.
- Managed messaging or event-driven services.
- Production-ready cloud deployment with stronger security, tested backups and improved availability.
- Automated testing and CI/CD integration.
- Cloud cost estimation and monitoring.
- Improved scalability and high availability.

## 12. Team Contributions

| Team Member | Responsibilities |
|---|---|
| Jaclyn Christy | Frontend development, user interface improvements, form validation, quality assurance, documentation and presentation preparation |
| Minha | Backend development, Docker integration, Kubernetes configuration and cloud infrastructure work |

## 13. Project Log

- **16 November 2026:** Initial application MVP created with blocker management, status tracking, SQLite persistence, notifications and Docker setup.
- **18 November 2026:** Frontend whitespace validation improved and tested. Kubernetes deployment configuration and Google Cloud configuration reviewed.

---

**BlockBridge — Making team dependencies and blockers easier to manage.**
