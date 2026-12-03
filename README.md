# JanSetu — Agentic AI Public Grievance Management System

**JanSetu** (जन सेतु — *bridge to the people*) is a student mini project that digitizes public grievance handling for civic issues. Citizens submit complaints through a web portal; **five AI agents** powered by local **Ollama** classify, prioritize, route, and suggest resolutions — while a floating **JanSetu Assistant** chatbot helps users navigate the portal.

> **Scope:** Local development only. No authentication, no Docker, no cloud deployment. Designed as a learning project demonstrating agentic AI patterns with FastAPI and a local LLM.

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Application Workflow](#application-workflow)
3. [Features](#features)
4. [AI Agents](#ai-agents)
5. [Tech Stack](#tech-stack)
6. [Project Structure](#project-structure)
7. [Folder Notes](#folder-notes)
8. [Installation Guide](#installation-guide)
9. [Running the Application](#running-the-application)
10. [Pages & URLs](#pages--urls)
11. [API Endpoints](#api-endpoints)
12. [Database Schema](#database-schema)
13. [How AI Works](#how-ai-works)
14. [Troubleshooting](#troubleshooting)
15. [License](#license)

---

## Project Overview

### What problem does it solve?

Citizens often face civic issues — broken roads, water leaks, power outages, garbage pile-ups, health hazards, and school infrastructure problems. Traditionally, routing these complaints to the correct government department is slow and manual.

**JanSetu** automates the intake process:

1. A citizen fills out a complaint form on the web portal.
2. Four specialized AI agents analyze the complaint in sequence.
3. The system assigns a **category**, **priority**, **department**, and **suggested resolution**.
4. An admin can review, update status, and manage complaints from a dashboard.
5. A chatbot assistant answers FAQs, gives portal tours, and looks up complaint status.

### Who uses it?

| Role | What they do |
|------|-------------|
| **Citizen** | Submit complaints, view history, check details and AI analysis |
| **Admin** | View dashboard stats, update status/department, delete complaints |
| **Assistant (chatbot)** | Help any visitor with FAQs, navigation, and complaint lookup |

### Architecture at a glance

```
┌─────────────┐     HTTP/REST      ┌──────────────────┐     SQLAlchemy     ┌─────────────┐
│  Frontend   │ ◄──────────────► │  FastAPI Backend │ ◄────────────────► │   SQLite    │
│  (HTML/JS)  │                    │  + 5 AI Agents   │                    │ complaints.db│
└─────────────┘                    └────────┬─────────┘                    └─────────────┘
                                              │
                                              │ LangChain
                                              ▼
                                     ┌──────────────────┐
                                     │  Ollama (local)  │
                                     │  llama3.2 model  │
                                     └──────────────────┘
```

---

## Application Workflow

### End-to-end complaint flow

```mermaid
flowchart TD
    A[Citizen opens Submit page] --> B[Fills form: name, email, title, description, location]
    B --> C[POST /api/complaints/]
    C --> D[Agent 1: Classifier]
    D --> E[Agent 2: Prioritizer]
    E --> F[Agent 3: Router]
    F --> G[Agent 4: Resolution]
    G --> H[Save to SQLite with agent_logs]
    H --> I[Return complaint ID to citizen]
    I --> J[Citizen views History / Details / AI Analysis]
    J --> K[Admin updates status on Dashboard]
```

### Citizen journey

1. **Home** — Learn about the portal and AI agents.
2. **Submit** — File a new complaint (waits ~30–60s while agents process).
3. **History** — Browse all complaints with search and filters.
4. **Details** — View full complaint info, department, and status.
5. **AI Analysis** — See each agent's output and reasoning step-by-step.
6. **Chatbot** — Ask questions anytime via the floating assistant widget.

### Admin journey

1. Open **Admin Dashboard** — see total complaints, breakdown by category/priority/department.
2. Select a complaint — update status, change department, add admin notes.
3. Delete complaints if needed (no login required in this demo).

### Chatbot workflow

```mermaid
flowchart TD
    A[User sends message] --> B{Fast-path match?}
    B -->|FAQ / status / stats| C[Instant local reply]
    B -->|Open-ended question| D[Ollama LLM with FAQ context + tools]
    D --> E[Reply with complaint lookup if ID detected]
    C --> F[Display in chat widget]
    E --> F
```

Fast-path replies skip Ollama for common questions (e.g. "How do I file a complaint?", "Status of complaint #5") so responses are near-instant.

---

## Features

| Module | Description |
|--------|-------------|
| **Submit Complaint** | Citizen form; four agents process each submission sequentially |
| **Complaint History** | Searchable table with category, priority, and status filters |
| **Complaint Details** | Full view of a single complaint with department and timeline |
| **AI Analysis** | Agent pipeline output, reasoning, and suggested resolution |
| **Admin Dashboard** | Stats, breakdown charts, update status/department, delete (no login) |
| **JanSetu Assistant** | Floating chatbot — FAQs, portal tour, complaint status, quick replies |

---

## AI Agents

| Agent | Role | When it runs |
|-------|------|-------------|
| **Classifier** | Category (Road / Water / Electricity / Garbage / Health / Education) + summary | On complaint submit |
| **Prioritizer** | Priority (Low / Medium / High / Urgent) with reasoning | On complaint submit |
| **Router** | Suggested government department | On complaint submit |
| **Resolution** | Suggested resolution steps and `ai_analysis` text | On complaint submit |
| **Assistant** | Chatbot on all pages — fast local replies for FAQs/status; Ollama for open questions | On user chat message |

Each complaint submission logs every agent step in `agent_logs` (visible on the AI Analysis page).

### Complaint categories

- Road
- Water
- Electricity
- Garbage
- Health
- Education

### Government departments (seeded)

| Category | Department |
|----------|-----------|
| Road | Public Works Department |
| Water | Water Supply Department |
| Electricity | Electricity Board |
| Garbage | Sanitation Department |
| Health | Health Department |
| Education | Education Department |

### Status lifecycle

`Submitted` → `Under Review` → `In Progress` → `Resolved` → `Closed`

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3.10+, FastAPI |
| Frontend | HTML, CSS, Bootstrap 5, Vanilla JavaScript |
| Database | SQLite (`complaints.db`) via SQLAlchemy ORM |
| AI | Ollama (local LLM) via LangChain (`llama3.2` default) |
| Server | Uvicorn (ASGI) |

**Not included:** Docker, cloud hosting, user authentication, CrewAI, RAG/ChromaDB.

---

## Project Structure

```
Agentic AI_Based Public Grievance Management System/
│
├── backend/                         # Python backend package
│   ├── main.py                      # FastAPI entry point, serves API + frontend
│   ├── config.py                    # Settings, categories, departments
│   ├── agents/
│   │   ├── complaint_agents.py      # 4-agent complaint pipeline
│   │   ├── chatbot_agent.py         # JanSetu Assistant
│   │   └── faq_knowledge.py         # FAQ content for chatbot
│   ├── database/                    # DB code (models, connection, seed)
│   │   ├── connection.py            # Engine, session, init, migrations
│   │   ├── models.py                # Complaint, Department, Status tables
│   │   └── seed_data.py             # 8 sample complaints
│   ├── routes/
│   │   ├── complaints.py            # CRUD API
│   │   ├── dashboard.py             # Stats API
│   │   └── chat.py                  # Chatbot API
│   ├── schemas/
│   │   ├── complaint.py             # Pydantic request/response models
│   │   └── chat.py
│   └── services/
│       ├── ai_service.py            # Agent pipeline + keyword fallback
│       └── complaint_service.py     # Business logic
│
├── frontend/                        # Static web UI
│   ├── index.html                   # Home
│   ├── submit.html                  # Submit complaint
│   ├── history.html                 # Complaint list
│   ├── details.html                 # Single complaint view
│   ├── analysis.html                # AI agent output
│   ├── admin.html                   # Admin dashboard
│   ├── css/style.css                # Design system
│   └── js/                          # Page scripts + chatbot.js
│
├── database/                        # SQLite data storage (runtime)
│   ├── .gitkeep                     # Keeps folder in git
│   └── complaints.db                # Created on first run (not in git)
│
├── uploads/                         # File attachments (runtime)
│   └── .gitkeep                     # Keeps folder in git
│
├── requirements.txt                 # Python dependencies
├── run.py                           # Start server (uvicorn)
├── seed.py                          # Manual database seeding
└── README.md
```

---

## Folder Notes

### Why are there two `database` folders?

They look similar but serve **different purposes**:

| Folder | Purpose |
|--------|---------|
| **`database/`** (project root) | **Data storage** — the actual SQLite file `complaints.db` is created here at runtime |
| **`backend/database/`** | **Python code** — SQLAlchemy models, connection logic, and seed data |

The app is configured to store the DB file in the root folder:

```python
# backend/config.py
DATABASE_DIR = BASE_DIR / "database"
DATABASE_URL = f"sqlite:///{DATABASE_DIR / 'complaints.db'}"
```

- `backend/database/` = **how** the app talks to the database
- `database/` = **where** the database file lives on disk

### Why are there `.gitkeep` files?

Git does not track empty folders. Two placeholder files exist so required directories are present after cloning:

| File | Folder it preserves |
|------|---------------------|
| `database/.gitkeep` | SQLite storage folder (before `complaints.db` is created) |
| `uploads/.gitkeep` | User file upload folder (before any attachments exist) |

These are **not duplicates** — each belongs to a different folder.

---

## Installation Guide

### Prerequisites

| Requirement | Notes |
|-------------|-------|
| **Python 3.10+** | Tested on Python 3.14. Use flexible versions from `requirements.txt`. |
| **Ollama** | [Download](https://ollama.com) and install for your OS. |
| **Git** (optional) | Only needed if cloning the repository. |

### Step 1 — Get the project

```bash
# If you have the zip, extract it and open a terminal in the folder:
cd "Agentic AI_Based Public Grievance Management System"
```

### Step 2 — Create a virtual environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**Linux / macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3 — Install Python dependencies

```bash
pip install -r requirements.txt
```

**Dependencies installed:**

| Package | Purpose |
|---------|---------|
| `fastapi` | Web framework and REST API |
| `uvicorn` | ASGI server |
| `sqlalchemy` | Database ORM |
| `pydantic` | Data validation |
| `langchain-ollama` | Ollama LLM integration |
| `python-multipart` | File upload support |
| `email-validator` | Email field validation |

### Step 4 — Install and start Ollama

1. Install Ollama from [ollama.com](https://ollama.com).
2. Open a **separate terminal** and start the Ollama server:

```bash
ollama serve
```

3. Pull the default model (one-time download):

```bash
ollama pull llama3.2
```

> **Tip:** Keep the Ollama terminal running while using JanSetu. AI features require it.

### Step 5 — Verify Ollama is running

```bash
curl http://localhost:11434/api/tags
```

You should see a JSON response listing installed models.

### Step 6 — (Optional) Seed sample data

```bash
python seed.py           # Add 8 sample complaints if DB is empty
python seed.py --reset   # Delete DB and re-seed from scratch
```

> **Note:** Stop the server before running `seed.py --reset` to avoid a database lock error.

### Environment variables (optional)

| Variable | Default | Description |
|----------|---------|-------------|
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Ollama API URL |
| `OLLAMA_MODEL` | `llama3.2` | Model name (e.g. `mistral`) |

Set in your shell before starting the app:

```powershell
# Windows PowerShell
$env:OLLAMA_MODEL = "mistral"
python run.py
```

---

## Running the Application

### Start the server

With your virtual environment activated and Ollama running:

```bash
python run.py
```

You should see:

```
==================================================
  JanSetu - Agentic AI Grievance System
  Agents: Classifier | Prioritizer | Router | Resolution | Assistant
==================================================
[OK] Server ready at http://localhost:8000
==================================================
```

### Open in browser

Go to **http://localhost:8000**

### Stop the server

Press `Ctrl + C` in the terminal running `run.py`.

### What happens on first run?

1. `database/complaints.db` is created automatically.
2. Department and status tables are seeded with default values.
3. Sample complaints are added if the database is empty.
4. The `uploads/` folder is created for file attachments.

---

## Pages & URLs

| Page | URL | Description |
|------|-----|-------------|
| Home | http://localhost:8000 | Portal landing page, agent overview |
| Submit Complaint | http://localhost:8000/submit.html | File a new complaint |
| Complaint History | http://localhost:8000/history.html | Browse and filter complaints |
| Complaint Details | http://localhost:8000/details.html?id=1 | Single complaint view |
| AI Analysis | http://localhost:8000/analysis.html?id=1 | Agent pipeline output |
| Admin Dashboard | http://localhost:8000/admin.html | Stats and management |
| API Docs (Swagger) | http://localhost:8000/docs | Interactive API documentation |
| Health Check | http://localhost:8000/api/health | Server status JSON |

The **JanSetu Assistant** chat widget appears on all pages (bottom-right corner).

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/complaints/` | Submit complaint (runs 4 agents) |
| `GET` | `/api/complaints/` | List complaints (search/filter params) |
| `GET` | `/api/complaints/recent` | Recent complaints |
| `GET` | `/api/complaints/{id}` | Get complaint details |
| `PUT` | `/api/complaints/{id}` | Update complaint (admin) |
| `DELETE` | `/api/complaints/{id}` | Delete complaint (admin) |
| `GET` | `/api/complaints/departments` | List departments |
| `GET` | `/api/complaints/statuses` | List statuses |
| `GET` | `/api/dashboard/stats` | Dashboard statistics |
| `POST` | `/api/chat/` | JanSetu Assistant chat |
| `GET` | `/api/health` | Health check |

### Example: submit a complaint

```bash
curl -X POST http://localhost:8000/api/complaints/ \
  -H "Content-Type: application/json" \
  -d '{
    "citizen_name": "Rahul Sharma",
    "citizen_email": "rahul@example.com",
    "title": "Broken road near school",
    "description": "Large pothole on Main Street causing accidents.",
    "location": "Main Street, Sector 12"
  }'
```

### Example: chat with assistant

```bash
curl -X POST http://localhost:8000/api/chat/ \
  -H "Content-Type: application/json" \
  -d '{"message": "How do I file a complaint?"}'
```

---

## Database Schema

### Tables

**`departments`** — Government departments (seeded on first run)

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key |
| name | VARCHAR(100) | Department name |
| description | VARCHAR(300) | What the department handles |

**`statuses`** — Complaint lifecycle states (seeded on first run)

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key |
| name | VARCHAR(50) | Status name |

**`complaints`** — Main complaint records

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Auto-increment primary key |
| citizen_name | VARCHAR(100) | Complainant name |
| citizen_email | VARCHAR(100) | Email address |
| citizen_phone | VARCHAR(20) | Phone (optional) |
| title | VARCHAR(200) | Complaint title |
| description | TEXT | Full description |
| location | VARCHAR(200) | Location (optional) |
| attachment_path | VARCHAR(500) | Uploaded file path |
| category | VARCHAR(50) | AI-assigned category |
| summary | TEXT | AI-generated summary |
| priority | VARCHAR(20) | Low / Medium / High / Urgent |
| ai_analysis | TEXT | Combined AI reasoning |
| suggested_resolution | TEXT | AI-suggested fix steps |
| agent_logs | TEXT | JSON log of each agent's output |
| department_id | INTEGER | FK → departments |
| status_id | INTEGER | FK → statuses |
| admin_notes | TEXT | Admin comments |
| created_at | DATETIME | Submission timestamp |
| updated_at | DATETIME | Last update timestamp |

### Relationships

```
departments (1) ──► (many) complaints
statuses    (1) ──► (many) complaints
```

---

## How AI Works

### Complaint submission — 4-agent pipeline

```
Citizen submits complaint
        │
        ▼
┌─────────────────────┐
│ 1. Classifier Agent │  → category + summary
└─────────┬───────────┘
          ▼
┌─────────────────────┐
│ 2. Prioritizer    │  → priority + reasoning
└─────────┬───────────┘
          ▼
┌─────────────────────┐
│ 3. Router Agent     │  → suggested department
└─────────┬───────────┘
          ▼
┌─────────────────────┐
│ 4. Resolution Agent │  → suggested steps + ai_analysis
└─────────┬───────────┘
          ▼
   Saved to SQLite
   (agent_logs as JSON)
```

- Each agent calls Ollama with a specialized prompt and expects a JSON response.
- All agent outputs are stored in `agent_logs` for transparency.
- Submission with a local LLM typically takes **30–60 seconds**.
- If Ollama is unavailable, a **keyword-based fallback** assigns category, priority, and department.

### Chatbot — Assistant agent

| Query type | How it is handled |
|------------|-------------------|
| FAQs ("How do I submit?") | Instant reply from `faq_knowledge.py` |
| Complaint status ("Status of #5") | Database lookup by ID |
| Portal stats ("How many complaints?") | Aggregated from database |
| Open-ended questions | Ollama LLM with FAQ context and tools |

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `ModuleNotFoundError: No module named 'fastapi'` | Activate venv and run `pip install -r requirements.txt` |
| `pydantic-core` build fails on Python 3.14 | Use `pydantic>=2.11` (already in requirements.txt) |
| Complaint submit hangs or fails | Ensure Ollama is running: `ollama serve` |
| `ollama: command not found` | Install Ollama from [ollama.com](https://ollama.com) |
| `seed.py --reset` permission error | Stop the server first (`Ctrl+C`), then re-run seed |
| Uvicorn reload traceback on Windows | Harmless hot-reload noise; server restarts normally |
| Chatbot slow on simple questions | Fast-path handles FAQs instantly; only open questions use Ollama |
| Empty complaint list | Run `python seed.py` to add sample data |

---

## License

Student mini project for educational use.
