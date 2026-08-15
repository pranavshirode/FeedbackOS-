# FeedbackOS

FeedbackOS is a specialized product feedback lifecycle tracker designed to be the single source of truth for customer feature requests. 

It was built specifically for the **FlytBase GTM Hackathon**.

## 🚨 The Problem
Customer feedback is highly fragmented across calls, support conversations, knowledge-base entries, product tools, and development backlogs. There is often no single end-to-end record showing what was requested, how it was triaged, who owns it, what stage it is in, whether it shipped, and whether the customer actually used it after it shipped.

## 💡 The Solution
FeedbackOS tracks the **entire lifecycle** of product feedback:
1. **Intake & Triage**: Raw customer feedback is instantly parsed by **Kimi K2.6 (Moonshot AI)** to classify intent, extract business context, and route it to the right team.
2. **Duplicate Detection**: A local **ChromaDB vector store** runs a semantic similarity search on all incoming feedback. If a matching feature is found, the system intelligently links it, adding "votes" rather than creating duplicate tickets.
3. **Lifecycle Tracking**: Requests move through a pipeline (`New` -> `Product Review` -> `Development` -> `Shipped`).
4. **Adoption Tracking**: Once shipped, FeedbackOS tracks if a demo was given, if the customer tried the feature, and captures post-shipment feedback.

## 🏗️ Architecture

- **Backend**: Python / Flask API
- **AI Models**: Moonshot Kimi K2.6 API (`moonshot-v1-8k`) for LLM reasoning and triage.
- **Vector Database**: ChromaDB (local) for semantic deduplication and search.
- **Relational Database**: SQLite for structured lifecycle, adoption, and relationship data.
- **Frontend**: React + Vite SPA.

## 🚀 How to Run Locally

You will need to start both the Python backend and the React frontend in two separate terminal windows.

### 1. Start the Backend API
The backend runs on `http://localhost:8000`. We have provided a startup script for convenience:
```bash
cd /home/pranav/Desktop/flytBase
./start.sh
```

*(Alternatively, you can run: `PYTHONPATH=. python3 backend/main.py`)*

### 2. Start the Frontend
The frontend runs on `http://localhost:5174` (or `5173`).
```bash
cd /home/pranav/Desktop/flytBase/frontend
npm install
npm run dev
```

Open your browser and navigate to the local Vite network URL shown in your terminal (e.g., `http://localhost:5174`) to access the dashboard!
