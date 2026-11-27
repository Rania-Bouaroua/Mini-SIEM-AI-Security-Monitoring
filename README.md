
<div align="center">

# Mini-SIEM
### AI-Enhanced Security Monitoring & Automated Incident Response

**From authentication logs to actionable security intelligence using the ELK Stack, Machine Learning and SOAR.**

![Python](https://img.shields.io/badge/Python-Security_Automation-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web_Application-000000?logo=flask&logoColor=white)
![Elasticsearch](https://img.shields.io/badge/Elasticsearch-8.12.1-005571?logo=elasticsearch&logoColor=white)
![Kibana](https://img.shields.io/badge/Kibana-8.12.1-E8478B?logo=kibana&logoColor=white)
![Logstash](https://img.shields.io/badge/Logstash-8.12.1-005571?logo=elastic&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Containerization-2496ED?logo=docker&logoColor=white)
![Security](https://img.shields.io/badge/Focus-Cybersecurity-16A34A)
![Status](https://img.shields.io/badge/Status-Academic_Project-blue)

**Security Engineering • Log Analytics • Anomaly Detection • SOAR**

</div>

---

## Overview

**Mini-SIEM** is an academic Security Information and Event Management project designed to collect, process, analyze and visualize authentication-related security events.

The system combines a Flask authentication application with the **ELK Stack**, machine-learning-based anomaly detection, user behavior risk scoring and SOAR-inspired alert response.

Its objective is to demonstrate how raw authentication logs can be transformed into actionable security insights.

## Project Objectives

- Centralize authentication events.
- Track successful and failed login attempts.
- Detect suspicious authentication patterns.
- Identify possible brute-force activity.
- Visualize events through Kibana dashboards.
- Enhance alert prioritization using anomaly detection and UEBA-inspired risk scores.
- Demonstrate automated email notifications and simulated IP blocking.

---

## Core Features

### Authentication Monitoring

- Flask-based authentication interface.
- Logging of successful and failed login attempts.
- User and source IP tracking.
- Authentication failure reason classification.
- Role-based access to security monitoring interfaces.

### Log Collection & Visualization

- Filebeat-based log collection.
- Logstash parsing and enrichment.
- Elasticsearch indexing and querying.
- Kibana dashboards for authentication analysis.
- Monitoring of failed logins and suspicious IP activity.

### AI-Assisted Threat Detection

- Machine-learning anomaly detection.
- User behavior analysis.
- UEBA-inspired risk scoring.
- Alert fusion and risk prioritization.
- Identification of unusual authentication behavior.

### SOAR-Inspired Response

- Detection of HIGH-severity alerts.
- Automated administrator email notifications.
- Simulated blocking of suspicious public IP addresses.
- Tracking of alerts already processed.

**Important:** IP blocking is simulated in the public-safe version. It does not enforce firewall rules.

---

## System Architecture

```text
                  USER AUTHENTICATION
                          |
                          v
                 +------------------+
                 | Flask Web App    |
                 | Login / Sessions |
                 +--------+---------+
                          |
                          v
                 +------------------+
                 | Authentication   |
                 | Event Logs       |
                 +--------+---------+
                          |
                          v
                 +------------------+
                 | Filebeat         |
                 | Log Collection   |
                 +--------+---------+
                          |
                          v
                 +------------------+
                 | Logstash         |
                 | Parse / Enrich   |
                 +--------+---------+
                          |
                          v
                 +------------------+
                 | Elasticsearch    |
                 | Event Storage    |
                 +--------+---------+
                          |
             +------------+-------------+
             |                          |
             v                          v
     +----------------+          +----------------+
     | Kibana         |          | AI Analysis    |
     | Visualization  |          | ML / UEBA      |
     +----------------+          +--------+-------+
                                         |
                                         v
                                +----------------+
                                | Risk Scoring & |
                                | Alert Fusion   |
                                +--------+-------+
                                         |
                                         v
                                +----------------+
                                | SOAR Response  |
                                | Email / Sim.   |
                                +----------------+
```

The diagram summarizes the intended architecture. Individual modules require their corresponding services and configuration to operate together.

---

## Technology Stack

| Component | Technologies |
|---|---|
| Backend | Python, Flask |
| Authentication | Flask Sessions, Password Hashing |
| Log Collection | Filebeat |
| Data Processing | Logstash |
| Search & Storage | Elasticsearch |
| Visualization | Kibana |
| Database | MySQL |
| Machine Learning | Python-based anomaly detection |
| Behavioral Analytics | UEBA-inspired risk scoring |
| Incident Response | Python, SMTP, SOAR-inspired automation |
| Infrastructure | Docker, Docker Compose |

---

## Project Structure

```text
siem_project/
├── ai/
│   ├── alert_fusion.py
│   ├── ml_anomaly.py
│   ├── ueba_risk_score.py
│   └── models/
│
├── app/
│   ├── app.py
│   ├── auth.py
│   ├── users.py
│   ├── soar.py
│   ├── templates/
│   └── static/
│
├── elastic/
│   └── docker-compose.yml
│
├── logstash/
│   └── logstash.conf
│
├── logs/
│
├── filebeat.yml
├── .gitignore
└── README.md
```

---

## Installation & Setup

### Prerequisites

- Python 3
- Docker Desktop with Docker Compose
- Git
- Available local ports for the selected services

### 1. Clone the repository

```bash
git clone https://github.com/Rania-Bouaroua/Mini-SIEM-AI-Security-Monitoring.git
cd Mini-SIEM-AI-Security-Monitoring
```

### 2. Create a Python virtual environment

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the project's Python dependencies according to the imports used by its modules.

### 3. Configure MySQL credentials

From the repository root, define the credentials used by Docker Compose:

```powershell
$env:MYSQL_ROOT_PASSWORD = Read-Host "MySQL root password" -MaskInput
$env:MYSQL_PASSWORD = Read-Host "MySQL application password" -MaskInput
```

Alternatively, copy `elastic/.env.example` to `elastic/.env` (ignored by Git) and set the values there;
Docker Compose reads it automatically. Keep a copy of these passwords in a password manager.

The Flask application and the helper scripts (`app/add_user.py`, `app/list_users.py`) read the same
`MYSQL_PASSWORD` variable through `app/db_config.py`, so run them from the same terminal session.
Optional overrides: `MYSQL_HOST` (default `127.0.0.1`), `MYSQL_PORT` (`3307`), `MYSQL_USER` (`authuser`),
`MYSQL_DATABASE` (`authdb`).

### 4. Start the infrastructure

```powershell
docker compose -f .\elastic\docker-compose.yml config
docker compose -f .\elastic\docker-compose.yml up -d
```

Default local service addresses:

| Service | Local Address |
|---|---|
| Elasticsearch | http://localhost:9200 |
| Kibana | http://localhost:5601 |
| MySQL | localhost:3307 |
| Logstash monitoring | http://localhost:9600 |

The development stack disables Elasticsearch authentication and therefore must remain isolated from untrusted networks.

**Note:** The Compose configuration expects `logs/auth_app.log` to exist for its Logstash file mount. Create an empty local file if necessary.

### 5. Configure Log Collection

Configure Filebeat to read the local authentication logs and forward them to the ingestion pipeline.

Verify the paths and output configuration inside `filebeat.yml`.

The Filebeat executable must be installed and started separately if it is not included in the Docker Compose stack.

### 6. Configure SOAR Email Notifications

Set the following environment variables locally:

```text
SOAR_ADMIN_EMAIL
SOAR_FROM_EMAIL
SOAR_EMAIL_APP_PASSWORD
ES_HOST
ES_INDEX
```

Example for entering configuration interactively in PowerShell:

```powershell
$env:SOAR_ADMIN_EMAIL = Read-Host "Administrator email"
$env:SOAR_FROM_EMAIL = Read-Host "Sender email"
$env:SOAR_EMAIL_APP_PASSWORD = Read-Host "Email app password" -MaskInput
```

Use a dedicated email application password. Never commit credentials to the repository.

### 7. Run the Flask Application

From the repository root, after installing the required dependencies and configuring the database:

```powershell
python .\app\app.py
```

Consult the application console for the configured local address.

### 8. Process High-Severity Alerts

After Elasticsearch contains the expected alert documents:

```powershell
python .\app\soar.py
```

The SOAR module sends notifications for selected alerts and performs simulated IP-blocking actions.

---

## Monitoring & Detection

### Authentication Event Fields

Example of the type of authentication event produced by the system:

```text
2026-10-26T10:30:00Z;user=demo_user;ip=192.0.2.10;status=FAIL;reason=bad_password
```

*Example data only.*

### Security Analysis

The project's security analytics modules are designed around:

- Authentication failure frequency.
- Suspicious source IP activity.
- Unusual user behavior.
- Combined risk indicators.
- Severity-based alert processing.

The precise detection thresholds and model behavior depend on the code and runtime configuration.

---

## Security Considerations

Mini-SIEM is an **academic demonstration system**, not a production-ready security platform.

- Never hardcode passwords, email application credentials or API keys.
- Keep real `.env` files outside version control.
- Do not commit real authentication logs or personal information.
- Use strong passwords and appropriate database permissions.
- Restrict development services to the local machine.
- Do not expose an Elasticsearch instance with authentication disabled.
- Use simulated IP blocking during demonstrations.
- Review authorization and error handling before deployment.
- Rotate any credentials that were previously exposed.

---

## Academic Context

Developed as a collaborative academic cybersecurity project at the **Université Internationale de Rabat (UIR)**.

The project explores security monitoring, centralized logging, threat detection and incident response.

### Learning Outcomes

- SIEM pipeline design
- Security log engineering
- Elasticsearch and Kibana integration
- Authentication monitoring
- Anomaly detection
- Risk scoring and alert triage
- Docker-based infrastructure
- Defensive security automation

**Team project:** Contributions should be attributed to all verified team members.

---

## Future Improvements

- More robust ML model evaluation
- Additional log sources
- Advanced Kibana dashboards
- Secure Elasticsearch authentication
- Expanded UEBA risk models
- Automated tests and CI/CD
- Improved alert lifecycle management
- Production-grade credential handling
- Audited response actions with operator approval

---

<div align="center">

**Mini-SIEM — From Security Events to Intelligent Threat Detection.**

*Built for cybersecurity learning, investigation and defensive monitoring.*

</div>
