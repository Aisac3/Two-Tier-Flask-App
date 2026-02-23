# DevOps Two-Tier Project

A 2-tier Flask + MySQL web application, containerized with Docker and deployed via Jenkins CI/CD.

---

## How to Run

### Option 1: Docker Compose (recommended)

```bash
docker compose up -d --build
```

Access the app at **http://localhost:5000**

### Option 2: Local development

1. Install Python 3.9+, MySQL
2. `pip install -r requirement.txt`
3. Set env vars: `MYSQL_HOST`, `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_DB`
4. `python app.py`

---

## Features

- **Profile page** – Display profile and messages
- **Add message** – Submit messages via form (stored in MySQL)
- **Delete message** – Delete messages with the × button
- **Message stats** – Total message count displayed and updated live

---

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Home page with messages |
| `/submit` | POST | Add a new message |
| `/message/<id>` | DELETE | Delete a message by ID |
| `/health` | GET | Health check (app + DB status) |
| `/api/stats` | GET | Returns `{ "total_messages": N }` |

---

## Recent Changes

### App
- Added `/health` endpoint for Docker/K8s health checks
- Added `/api/stats` for message count
- Added `DELETE /message/<id>` to remove messages
- Stats bar and delete buttons in the UI

### Dockerfile
- Installed `curl` for healthcheck support

### Jenkinsfile
- Added **Verify deployment** stage after deploy
- Runs `curl -f /health` and `curl /api/stats` to confirm app is up
