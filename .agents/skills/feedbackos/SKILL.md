---
name: feedbackos
description: |
  Build, maintain, debug, and extend FeedbackOS — a Product Feedback Lifecycle Tracker 
  for the FlytBase GTM Hackathon. Activate this skill when working on the FeedbackOS 
  application, its backend (FastAPI + SQLite + ChromaDB + Kimi API + Slack), its frontend 
  (vanilla HTML/CSS/JS), or any customer feedback lifecycle tracking features. Trigger on 
  mentions of: feedback lifecycle, feature request tracking, AI triage, customer adoption, 
  post-shipment feedback, duplicate detection, Slack notification, Kimi API, ChromaDB, 
  FeedbackOS, or the FlytBase hackathon.
---

# FeedbackOS — Development Skill

## Overview

FeedbackOS is a **Product Feedback Lifecycle Tracker** — the single source of truth for customer feedback from intake to adoption. It is NOT a CRM, Jira clone, chatbot, or generic ticket system.

**Core concept:** A single Feedback Request carries a continuous identity through its entire lifecycle:

```
Raw Input → AI Triage → Classification → Duplicate Check → Team Routing
    → Product Review → Development → Testing → Staging → Production
    → Shipped → Customer Adoption → Post-Shipment Feedback
    → AI Analysis → Linked New Requests
```

---

## User Entry Points

Different users interact with FeedbackOS through different channels:

| User | Entry Point | How They Interact |
|---|---|---|
| **Customer** | **Chat widget** on the FeedbackOS website | Types natural language queries/requests into a floating chat bubble. The system processes their input through AI triage, searches for existing features, and responds with match results or confirms a new request was logged. |
| **Solutions Engineer** | **Intake screen** (`#/intake`) | Pastes raw customer feedback from meetings, calls, or emails. Selects source and customer account. Triggers AI triage. |
| **Product Manager** | **Command Center** (`#/dashboard`) + **Request Detail** (`#/request/:id`) | Reviews pipeline, advances lifecycle stages, accepts/declines requests. |
| **Developer** | **Slack** (`#feature-requests` channel) | Receives rich Block Kit notifications when genuinely new feature requests are detected (no existing match found). Also notified of critical blocking bugs. |
| **Engineering Lead** | **Request Detail** (`#/request/:id`) | Tracks engineering sub-stages (dev → testing → staging → prod), manages attached bugs, resolves blockers. |
| **Anyone** | **Request List** (`#/requests`) | Browses, filters, and searches all feedback requests across the system. |

### Chat Widget (Customer-Facing)
The frontend includes a floating chat bubble (bottom-right corner) that allows customers to:
1. Ask about the status of a feature they requested
2. Submit new feature requests in natural language
3. Provide post-shipment feedback on features they've tried

The chat widget sends queries to `POST /api/search` (for lookups) or `POST /api/intake` (for new submissions).

### Slack (Developer-Facing)
Developers receive structured notifications via Slack Incoming Webhooks when:
1. A genuinely new feature request is created (no ChromaDB match ≥ 0.75 similarity)
2. A critical blocking bug is attached to a request in the engineering pipeline
3. Post-shipment AI analysis detects a new requirement spawned from feedback

---

## Project Structure

```
flytBase/
├── SOUL.md                        # AI personality and behavioral guidelines
├── AGENTS.md                      # Workspace rules
├── backend/
│   ├── __init__.py
│   ├── main.py                    # FastAPI entry point + lifespan + static serving
│   ├── config.py                  # Environment config (.env loader)
│   ├── seed_data.py               # Realistic demo data derived from dataset
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes.py              # All REST API endpoints
│   ├── db/
│   │   ├── __init__.py
│   │   ├── sqlite_db.py           # SQLite schema + CRUD operations
│   │   └── vector_db.py           # ChromaDB vector store operations
│   └── services/
│       ├── __init__.py
│       ├── data_ingester.py       # Markdown parser + dataset seeder
│       ├── kimi_service.py        # Kimi LLM integration (Moonshot API)
│       └── slack_service.py       # Slack Incoming Webhook integration
├── frontend/
│   ├── index.html                 # SPA shell (4 screens, hash routing)
│   ├── style.css                  # Enterprise-grade styling (Inter font, dark mode)
│   └── app.js                     # Frontend logic + API calls + rendering
├── data/                          # Synthetic dataset files (symlinked or copied)
│   ├── accounts.md
│   ├── feature_requests.md
│   ├── issues.md
│   ├── tasks.md
│   └── meeting_notes.md
├── .env                           # API keys (git-ignored)
├── .env.example                   # Template for required env vars
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Technology Stack

| Component | Technology | Notes |
|---|---|---|
| Backend | **FastAPI** (Python) | Async, lightweight |
| LLM | **Kimi K2.6** via `api.moonshot.ai/v1` | OpenAI-compatible SDK |
| Vector DB | **ChromaDB** (persistent) | Local embeddings, SQLite-backed |
| Relational DB | **SQLite** | Lightweight, no server |
| Notifications | **Slack Incoming Webhooks** | Block Kit formatted messages |
| Frontend | **Vanilla HTML/CSS/JS** | No framework, Inter font |

---

## Key Configuration

### Environment Variables (`.env`)

```env
KIMI_API_KEY=your_moonshot_api_key_here
KIMI_BASE_URL=https://api.moonshot.ai/v1
KIMI_MODEL=kimi-k2.6
SLACK_WEBHOOK_URL=https://hooks.slack.com/services/YOUR/WEBHOOK/URL
SIMILARITY_THRESHOLD=0.75
```

### Kimi API Setup

```python
from openai import OpenAI

client = OpenAI(
    api_key=KIMI_API_KEY,
    base_url="https://api.moonshot.ai/v1"
)

response = client.chat.completions.create(
    model="kimi-k2.6",
    messages=[{"role": "user", "content": "..."}],
    response_format={"type": "json_object"}  # For structured outputs
)
```

### ChromaDB Setup

```python
import chromadb

client = chromadb.PersistentClient(path="./chroma_data")
collection = client.get_or_create_collection(
    name="feedback_requests",
    metadata={"hnsw:space": "cosine"}
)
```

---

## Core Data Model

### Primary Tables

1. **`customers`** — Account records (51 synthetic accounts)
2. **`feedback_requests`** — The central object. Fields: `request_id`, `customer_id`, `title`, `description`, `raw_input`, `type`, `priority`, `owner_team`, `status`, `product_area`, `ai_confidence`, `parent_request_id`
3. **`lifecycle_events`** — Chronological stage transitions per request
4. **`bugs`** — Engineering issues attached to requests (can be blocking)
5. **`customer_adoption`** — Post-ship tracking: shipped, demo, tried, feedback
6. **`customer_feedback`** — Post-shipment feedback with AI analysis results
7. **`related_requests`** — Linked request relationships (spawned_from, duplicate_of)
8. **`slack_notifications`** — Audit log of Slack messages sent

### Lifecycle Stages (ordered)

```
new → product_review → development → testing → staging → production → shipped → adopted → closed
```

### Feedback Request Types

```
feature_request | bug | support
```

---

## AI Responsibilities

> **CRITICAL RULE:** The AI does NOT control application state. It classifies, extracts, reasons, and recommends. The backend validates and persists.

### 1. Initial Triage (`kimi_service.triage_feedback`)

**Input:** Raw customer text
**Output:**
```json
{
  "type": "feature_request",
  "title": "Automated Mission Triggering",
  "summary": "Customer wants missions to auto-start on new orders.",
  "team": "product",
  "priority": "high",
  "confidence": 0.94,
  "reason": "Requesting functionality that does not exist."
}
```

### 2. Similarity Confirmation (`kimi_service.check_similarity_reasoning`)

**Input:** Customer query + top ChromaDB match
**Output:** Boolean match confirmation + explanation

### 3. Post-Shipment Analysis (`kimi_service.analyze_post_shipment_feedback`)

**Input:** Original request + shipped feature + customer feedback
**Output:**
```json
{
  "is_new_request": true,
  "type": "feature_request",
  "title": "Battery-aware Mission Cancellation",
  "confidence": 0.89,
  "reason": "Requesting functionality not in the shipped feature."
}
```

### 4. Status Summarization (`kimi_service.summarize_lifecycle`)

**Input:** Request data + lifecycle events + bugs
**Output:** Human-readable status summary string

---

## API Endpoints

### Intake
- `POST /api/intake` — Submit raw feedback → AI triage → duplicate check → create or link → Slack if new

### Requests
- `GET /api/requests` — List all (filterable by status, type, team, product_area)
- `GET /api/requests/{id}` — Full detail with lifecycle, bugs, adoption, feedback
- `PATCH /api/requests/{id}/advance` — Move to next lifecycle stage
- `POST /api/requests/{id}/bugs` — Attach a bug
- `PATCH /api/bugs/{id}` — Update bug status

### Adoption & Feedback
- `PATCH /api/requests/{id}/adoption` — Update adoption milestones
- `POST /api/requests/{id}/feedback` — Submit post-shipment feedback → AI analysis

### Search & Dashboard
- `POST /api/search` — Semantic feature search → match or Slack notification
- `GET /api/dashboard` — Command center stats
- `GET /api/requests/{id}/summary` — AI lifecycle summary

---

## Frontend Screens

### Screen 1 — Command Center (`#/dashboard`)
Operational cockpit: status pipeline counts, recent activity, attention-required items.

### Screen 2 — Intake (`#/intake`)
Raw feedback submission with animated AI processing states. Shows triage result and duplicate check before creating request.

### Screen 3 — Request Detail (`#/request/:id`)
**The visual centerpiece.** Lifecycle visualization (vertical pipeline), engineering sub-stages, blocking bugs, customer adoption tracker, activity timeline, post-shipment feedback, linked requests tree.

### Screen 4 — Request List (`#/requests`)
Filterable, sortable table of all feedback requests.

---

## The Intake Flow (Most Important)

This is the core workflow that everything revolves around:

```
1. Receive raw customer text + source + customer_id
2. Kimi AI: triage → type, title, summary, team, priority, confidence
3. ChromaDB: search for similar existing requests
4. If similarity ≥ 0.75:
   → Kimi confirms match relevance
   → Link to existing request
   → Return match with explanation
5. If similarity < 0.75:
   → Create NEW request in SQLite + ChromaDB
   → Create lifecycle event: "new"
   → Kimi generates Slack summary
   → Slack: send Block Kit notification to #feature-requests
   → Return new request + Slack confirmation
6. Log everything to SQLite
```

---

## Slack Notification Format

When a genuinely new request is detected (no existing match), send to Slack:

```
🆕 New Feature Request — No Existing Match
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📝 Raw Input: "We want battery-aware mission cancellation..."
🤖 AI Triage:
  Type: Feature Request
  Title: Battery-aware Mission Cancellation
  Team: Product + Engineering
  Priority: High (89% confidence)
📦 Product Area: missions
🔍 Closest existing: "Scheduled recurring missions" (42% similarity)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## Development Guidelines

### When Adding New AI Prompts
- Always request JSON output with `response_format={"type": "json_object"}`
- Include confidence scores and reasoning in every AI response
- Validate AI output on the backend before persisting
- Handle API errors gracefully (rate limits, timeouts)

### When Modifying the Data Model
- Update `sqlite_db.py` schema AND the `init_db()` function
- If adding fields to `feedback_requests`, also update ChromaDB document construction in `vector_db.py`
- Update the data ingester if new fields need to be parsed from dataset files

### When Adding API Endpoints
- Follow existing patterns in `routes.py`
- Return consistent JSON response shapes
- Log lifecycle events for any state changes
- Check for Slack notification triggers

### When Modifying Frontend
- Use hash-based routing (`#/dashboard`, `#/intake`, etc.)
- Follow the existing CSS design tokens (colors, spacing, typography)
- Ensure all interactive elements have unique IDs for testing
- Keep animations restrained — enterprise-grade, not playful

### When Working with the Dataset
- All 5 files are markdown tables (pipe-delimited)
- Parse with regex, not markdown libraries
- Data is synthetic — label it as such
- Do not invent FlytBase customer data beyond the dataset

---

## Common Tasks

### Starting the Dev Server
```bash
cd /home/pranav/Desktop/flytBase
pip install -r requirements.txt
uvicorn backend.main:app --reload --port 8000
```

### Testing the Full Lifecycle
```bash
# 1. Intake raw feedback
curl -X POST http://localhost:8000/api/intake \
  -H "Content-Type: application/json" \
  -d '{"raw_text": "We need recurring scheduled missions", "source": "meeting", "customer_id": "acct-001"}'

# 2. Advance through lifecycle stages
curl -X PATCH http://localhost:8000/api/requests/FR-1057/advance

# 3. Attach a bug
curl -X POST http://localhost:8000/api/requests/FR-1057/bugs \
  -H "Content-Type: application/json" \
  -d '{"title": "Telemetry timeout", "severity": "high"}'

# 4. Submit post-shipment feedback
curl -X POST http://localhost:8000/api/requests/FR-1057/feedback \
  -H "Content-Type: application/json" \
  -d '{"feedback_text": "Works great, but we also need battery-aware cancellation"}'
```

### Resetting the Database
```bash
rm -rf backend/data/feedbackos.db backend/data/chroma_data/
# Restart server — auto-ingests on next startup
```

---

## Seed Data

The file [seed_data.py](file:///home/pranav/Desktop/flytBase/backend/seed_data.py) contains realistic demo data derived from the actual FlytBase synthetic dataset. It is imported by `data_ingester.py` on first startup.

### What the Seed Data Covers

| Data | Count | Purpose |
|---|---|---|
| Customers | 14 accounts | Subset of the 51-account dataset, selected for diversity (industries, tiers, health) |
| Feedback Requests | 11 requests (FR-1001 to FR-1011) | One request at each lifecycle stage for demo coverage |
| Lifecycle Events | ~40 events | Full timeline history for each request |
| Bugs | 3 bugs | One blocking (testing), one resolved, one in-progress |
| Customer Adoption | 3 records | Shipped features at different adoption stages |
| Customer Feedback | 2 entries | One normal feedback, one that spawned a new request |
| Related Requests | 2 links | One spawned_from chain (FR-1008→FR-1011), one duplicate (FR-1006↔FR-1007) |
| Slack Notifications | 2 audit entries | Records of Slack messages sent for new requests |
| Demo Chat Queries | 8 queries | Test inputs with expected match/miss results |

### Demo Story Arc

The seed data tells a cohesive story:

1. **FR-1001** (Offline caching) — Full lifecycle from intake to shipped + adopted + positive feedback
2. **FR-1002** (Scheduled missions) — Shipped but customer hasn't tried it yet (adoption gap)
3. **FR-1003** (Alert thresholds) — Stuck in testing, blocked by BUG-001
4. **FR-1004** (Fleet comparison) — In active development
5. **FR-1005** (Role-based widgets) — Under product review, $215K revenue impact
6. **FR-1006 + FR-1007** — Duplicate detection demo (same feature, different wording)
7. **FR-1008 → FR-1011** — The linked request chain: webhook feature shipped → customer feedback → AI detects new requirement → spawns linked request
8. **FR-1009** (Multi-language) — Declined by product
9. **FR-1010** (Mapping layers) — In staging, almost ready for production

---

## References

- [SOUL.md](file:///home/pranav/Desktop/flytBase/SOUL.md) — AI personality and behavioral rules
- [Seed Data](file:///home/pranav/Desktop/flytBase/backend/seed_data.py) — Realistic demo data for all tables
- [Project Context](file:///home/pranav/Desktop/flytBase/Antigravity%20Project%20Context%20%E2%80%94%20FlytBase%20GTM%20Hackathon.md) — Full hackathon problem statement and design spec
- [Feature Requests Dataset](file:///home/pranav/Desktop/flytBase/feature_requests.md) — 56 synthetic feature requests
- [Accounts Dataset](file:///home/pranav/Desktop/flytBase/accounts.md) — 51 synthetic customer accounts
- [Issues Dataset](file:///home/pranav/Desktop/flytBase/issues.md) — 968 synthetic support/bug tickets
- [Tasks Dataset](file:///home/pranav/Desktop/flytBase/tasks.md) — 480 synthetic CS/SE tasks
- [Meeting Notes Dataset](file:///home/pranav/Desktop/flytBase/meeting_notes.md) — Synthetic meeting summaries
