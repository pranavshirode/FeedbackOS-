# FlytBase GTM Hackathon — Product Feedback Lifecycle Tracker

## 1. Context

We are participating in the **FlytBase GTM Hackathon — Solutions Engineer Track, Problem #3: Product Feedback Lifecycle Tracker**.

The goal is NOT to build a generic CRM, Jira clone, chatbot, or simple ticket management system.

We want to build a focused product that solves one core problem:

> Customer feedback is fragmented across calls, support conversations, knowledge-base entries, product, development, and the customer. There is no single end-to-end record showing what was requested, how it was triaged, who owns it, what stage it is in, whether it shipped, whether the customer actually used it, and what happened afterward.

Our product should become the **single source of truth for the lifecycle of customer feedback**.

---

# 2. Our Core Product Concept

Working name:

**FeedbackOS**

Core positioning:

> **From customer feedback to engineering delivery to customer adoption — one connected lifecycle.**

The central object in the application is a:

**Feedback Request**

Every request should have one continuous identity throughout its lifecycle.

---

# 3. The ONE User Story We Are Building Around

Do not expand the product into unrelated use cases.

Our primary user story is:

> A customer gives raw feedback. The system understands and triages it using AI, routes it to the correct team, tracks it through the product and engineering lifecycle, records whether the customer received and tried the shipped feature, captures post-shipment feedback, and determines whether that feedback represents a new request that should be linked back into the pipeline.

Example:

Customer says:

> "We want to automatically trigger a drone mission whenever a new order is created. Currently our operator has to manually start every mission."

The system should:

1. Ingest the raw text.
2. Classify it as a **Feature Request**.
3. Route it to **Product**.
4. Create a structured request.
5. Track it through:
   - New
   - Product Review
   - Development
   - Testing
   - Staging
   - Production
   - Shipped
6. Track engineering bugs attached to the request.
7. Track:
   - Demo given
   - Customer tried feature
   - Customer feedback received
8. Analyze post-shipment feedback.
9. Detect when feedback is actually a new request.
10. Create a new request linked to the original request.

The important relationship is:

Customer Request
→ Lifecycle
→ Shipped
→ Customer Feedback
→ New Request
→ Linked back to original

---

# 4. Core Workflow

The application should conceptually work like this:

RAW CUSTOMER INPUT
        ↓
AI TRIAGE
        ↓
Feature Request / Bug / Support
        ↓
TEAM ROUTING
        ↓
SINGLE FEEDBACK RECORD
        ↓
New
        ↓
Product Review
        ↓
Development
        ↓
Testing
        ↓
Staging
        ↓
Production
        ↓
Shipped
        ↓
Customer Adoption
        ↓
Customer Feedback
        ↓
AI FEEDBACK ANALYSIS
        ↓
Normal Feedback OR New Request
        ↓
If new request → create linked request

---

# 5. AI Responsibilities

AI should NOT control the application's state machine.

AI is responsible for understanding unstructured customer information.

AI should handle:

### A. Initial Triage

Input:

Raw customer text.

Output should contain structured information such as:

- type
- title
- summary
- owning team
- priority
- confidence
- reasoning

Possible types:

- Feature Request
- Bug
- Support

Example:

```json
{
  "type": "feature_request",
  "title": "Automated Mission Triggering",
  "summary": "Customer wants missions to automatically start when a new order is created.",
  "team": "product",
  "priority": "high",
  "confidence": 0.94,
  "reason": "The customer is requesting functionality that does not currently exist."
}
```

### B. Post-Shipment Feedback Analysis

Given:

- original request
- shipped feature
- customer feedback

AI should determine:

- Is this normal feedback?
- Is this actually a new request?
- What should the new request be called?
- How confident is the AI?
- Why does it believe this is a new request?

Example:

Customer:

> "The automatic trigger works well, but we'd also like the system to cancel a mission when battery drops below 20%."

AI:

```json
{
  "is_new_request": true,
  "type": "feature_request",
  "title": "Battery-aware Mission Cancellation",
  "confidence": 0.89,
  "reason": "The customer is requesting functionality not included in the shipped feature."
}
```

### C. Status Summarization

AI may summarize the current lifecycle into a concise internal/customer-ready update.

Example:

> "FR-1024 completed development and is currently in testing. One high-severity telemetry issue is blocking production deployment."

---

# 6. Application Screens

Keep the application focused. Do NOT create unnecessary screens.

## Screen 1 — Command Center

Purpose:

Give users an immediate overview of the feedback lifecycle.

Show:

- Total requests
- New
- Product Review
- Development
- Testing
- Staging
- Shipped
- Recent activity
- Requests requiring attention

The dashboard should feel like an operational cockpit, not a generic admin dashboard.

---

## Screen 2 — Intake

Purpose:

Allow the user to submit raw customer feedback.

Example:

```text
New Customer Feedback

Source:
Meeting Note

[large text input]

"We want to automatically trigger a drone mission whenever..."

[ Analyze Feedback ]
```

After clicking Analyze Feedback:

Show a clear AI processing state:

- Understanding request
- Identifying intent
- Determining ownership
- Estimating priority
- Creating structured request

Then display the AI triage result.

Example:

```text
FEATURE REQUEST                         94%

Automated Mission Triggering

Owner:
Product Team

Priority:
High

Reason:
Customer is requesting functionality
that is not currently available.

[ Create Request ]
```

---

# 7. Screen 3 — Request Detail

This is the MOST IMPORTANT screen.

It should be the visual centerpiece of the application.

Example:

```text
FR-1024
Automated Mission Triggering

Feature Request • High Priority

Customer: Acme Robotics
Owner: Product Team
```

Then show a visual lifecycle:

```text
New
 ✓
 ↓
Product Review
 ✓
 ↓
Development
 ✓
 ↓
Testing
 ● CURRENT
 ↓
Staging
 ○
 ↓
Production
 ○
 ↓
Shipped
 ○
```

The user should immediately understand where the request currently stands.

---

# 8. Request Timeline

Every request should have a chronological activity timeline.

Example:

```text
Aug 15
Request created
AI classified as Feature Request
Routed to Product

Aug 16
Product accepted request

Aug 18
Engineering started development

Aug 22
Development completed

Aug 23
Moved to Testing
```

The purpose is to answer:

> "What happened to this request?"

---

# 9. Engineering Lifecycle

Development should be split into:

- Development
- Testing
- Staging
- Production

Requests can have attached bugs.

Example:

```text
ENGINEERING

Development       ✓ Complete
Testing            ● Active
Staging            ○ Pending
Production         ○ Pending

BLOCKING ISSUES

BUG-221
Telemetry timeout during automated mission

Status: Open
Severity: High
Owner: Engineering
```

A blocking bug should be visually obvious.

---

# 10. Customer Adoption

After a request reaches Shipped, do NOT consider the lifecycle finished.

Track:

```text
CUSTOMER ADOPTION

✓ Feature shipped
✓ Demo given
✓ Customer tried feature
○ Feedback received
```

This distinction is important:

**Shipped does NOT equal customer adoption.**

---

# 11. Post-Shipment Feedback

After the customer tries the feature, allow feedback to be submitted.

Example:

```text
CUSTOMER FEEDBACK

"The automatic trigger works well, but we'd also like
the system to cancel a mission when battery drops
below 20%."

[ Analyze Feedback ]
```

The AI should analyze this feedback.

If it is a new request, show:

```text
POTENTIAL NEW REQUEST

Existing Feature:
Automated Mission Triggering

New Requirement:
Battery-aware Mission Cancellation

New Feature Request: 89%

[ Create Linked Request ]
```

---

# 12. Linked Request Visualization

This is an important differentiating feature.

Show:

```text
FR-1024
Automated Mission Triggering
        │
        │ shipped
        ↓
Customer Feedback
        │
        │ AI detected new requirement
        ↓
FR-1087
Battery-aware Mission Cancellation
        │
        ↓
NEW
```

The system should preserve the relationship between the original request and the new request.

---

# 13. Product + Engineering Routing

When feedback becomes a new request, make it clear that it is routed to both relevant teams.

Example:

```text
NEW REQUEST

FR-1087
Battery-aware Mission Cancellation

Type:
Feature Request

Routing:

✓ Product
✓ Engineering
```

---

# 14. Data Model

Use a simple relational structure.

Core entities:

```text
customers
feedback_requests
lifecycle_events
bugs
customer_feedback
related_requests
watchers
```

### feedback_requests

Suggested fields:

```text
id
customer_id
title
description
raw_input
type
priority
owner_team
status
ai_confidence
created_at
updated_at
```

### lifecycle_events

```text
id
request_id
stage
started_at
ended_at
actor
```

### bugs

```text
id
request_id
title
severity
status
assigned_to
```

### customer_feedback

```text
id
request_id
feedback
sentiment
is_new_request
linked_request_id
created_at
```

Do not over-engineer the database.

---

# 15. Architecture

Preferred architecture:

```text
React + Vite
      ↓
Backend API
      ↓
PostgreSQL
      ↓
LLM API
```

Potential stack:

- React
- Vite
- Tailwind CSS
- shadcn/ui
- FastAPI or Node backend
- PostgreSQL
- LLM API

Choose the stack based on the existing project setup if one already exists.

Do NOT introduce:

- Microservices
- Kafka
- Kubernetes
- complicated event buses
- unnecessary vector databases
- unnecessary infrastructure

This is a hackathon MVP.

---

# 16. Important Engineering Principle

The LLM should NOT directly modify application state.

Correct flow:

```text
Raw Input
   ↓
LLM
   ↓
Structured JSON
   ↓
Backend validation
   ↓
Database
   ↓
UI
```

The backend controls:

- lifecycle transitions
- state
- permissions
- history
- relationships
- persistence

The AI controls:

- classification
- extraction
- reasoning
- summarization
- similarity
- feedback interpretation

---

# 17. Dataset

The hackathon provides:

**se-dataset.zip**

It contains the feature request, issue, and meeting-note data that must be used as the raw source input for testing and demo.

DO NOT invent FlytBase customer data.

If synthetic data is required for UI states that aren't represented in the dataset, clearly keep it as demo/mock data rather than pretending it is real FlytBase data.

Before implementing the final ingestion logic, inspect the actual dataset and understand:

- file structure
- fields
- data types
- examples
- available customer information
- available feature requests
- available issues
- available meeting notes

Do not make assumptions about the dataset before inspecting it.

---

# 18. Demo Story

The final demo should be extremely simple.

## Part 1 — AI Triage

Feed three raw messages:

1. Feature request
2. Bug
3. Support issue

Show:

```text
Feature → Product
Bug → Engineering
Support → Support
```

The classification should happen automatically.

---

## Part 2 — Lifecycle

Take one feature request:

```text
New
 ↓
Product Review
 ↓
Development
 ↓
Testing
 ↓
Staging
 ↓
Production
 ↓
Shipped
```

Attach a bug during engineering.

Resolve it.

Move the request forward.

---

## Part 3 — Customer

After shipping:

```text
Demo Given ✓
Customer Tried ✓
```

Submit customer feedback.

Example:

> "We also want battery-aware mission cancellation."

AI detects that this is a new request.

Create:

```text
FR-1087
Battery-aware Mission Cancellation
```

Link it to the original request.

---

# 19. Product Philosophy

The product should answer these questions instantly:

### For Product

> What are customers asking for?

### For Engineering

> What are we currently building and what is blocking it?

### For Support / Solutions Engineering

> What happened to the customer's request?

### For Everyone

> Did the customer actually receive and use what we built?

### Most importantly

> What happened to this feedback from beginning to end?

---

# 20. What NOT to build

Do NOT turn this into:

- A generic CRM
- A generic Jira clone
- A chatbot
- A huge analytics platform
- A generic AI assistant
- A complicated project management system

The product's center of gravity must remain:

**Customer Feedback Lifecycle.**

---

# 21. Design Direction

The UI should feel:

- Modern
- Professional
- Enterprise-grade
- Clean
- Information-dense but not cluttered
- Strong visual hierarchy
- Dark/light neutral interface
- Clear status indicators
- Smooth but restrained animations

Avoid:

- excessive gradients
- excessive glassmorphism
- huge decorative elements
- generic AI-dashboard aesthetics
- unnecessary animations

The lifecycle visualization and request timeline should be the strongest visual elements.

---

# 22. Build Strategy

Before writing a lot of code:

1. Inspect the existing repository.
2. Inspect `se-dataset.zip`.
3. Understand the existing frontend/backend structure.
4. Identify what already exists.
5. Propose the minimal architecture.
6. Define the database schema.
7. Define the API endpoints.
8. Define the AI JSON contracts.
9. Build the core workflow.
10. Build the demo path.
11. Only then add bonus features.

Do not blindly rewrite an existing project.

---

# 23. Definition of Done

The MVP is successful when we can demonstrate this exact sequence without manually manipulating the database:

```text
Raw customer message
        ↓
AI triage
        ↓
Feature request created
        ↓
Product ownership
        ↓
Development
        ↓
Testing
        ↓
Staging
        ↓
Production
        ↓
Shipped
        ↓
Demo given
        ↓
Customer tried
        ↓
Customer feedback
        ↓
AI recognizes new request
        ↓
Linked feature request created
        ↓
Product + Engineering routing
```

If this flow works reliably and looks polished, we have a strong hackathon MVP.

## Important

Do not start by adding every bonus feature.

First make the **single end-to-end lifecycle** work perfectly.

After that, prioritize bonus features based on remaining time:

1. AI new-request detection
2. Development sub-stages
3. Timeline/stage duration
4. Customer adoption tracking
5. Duplicate detection
6. AI delay explanation
7. Auto-generated status update
8. Watch/ping functionality

The goal is **depth in one workflow**, not breadth across dozens of features.