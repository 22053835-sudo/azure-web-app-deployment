# Azure Deployment Dashboard
Original August 2025 static App Service demonstration by Aditya Shankar Das is preserved in `original/index.html`. The Flask dashboard, API, tests and documentation are new AI-assisted December 2026 enhancements, not original internship deliverables.

## Windows local setup
```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.venv\Scripts\python.exe -m flask --app app:create_app run
```
Open http://127.0.0.1:5000. Add a sample deployment record and inspect the health and API links. Stop the server with Ctrl+C and run `.venv\Scripts\python.exe -m pytest -v`.

## Architecture
Browser → Flask routes → SQLite (parameterized queries). Azure App Service is a proposed hosting target; Azure SQL and Blob Storage are optional future integrations. Environment variables only indicate configuration presence, not connectivity. Records are examples, not real deployments.

## Azure deployment guide
For a disposable demonstration, create a Linux Python App Service with a supported Python runtime, review pricing before provisioning, and deploy the project files using the portal or VS Code Azure extension. Configure startup command `gunicorn --bind 0.0.0.0:8000 'app:create_app()'`. Configure LOCAL_DATABASE to a writable persistent location if persistence is needed. Verify /health after deployment. SQLite is not suitable for multi-instance production workloads. Do not expose this unauthenticated write API publicly without authentication, authorization and rate limiting. Use Azure SQL with a supported driver and managed identity where possible, and Blob Storage SDK with managed identity for future integration. Neither integration is implemented or tested here. Remove unused cloud resources to avoid charges.

## Limitations
Local demonstration only; no cloud resources provisioned, no production security audit, no actual Azure SQL or Blob operations. The original HTML describes Free Tier hosting but does not prove current deployment.
