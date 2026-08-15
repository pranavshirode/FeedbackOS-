# FeedbackOS — Seed Data (Synthetic)
#
# This module provides realistic demo data derived from the FlytBase synthetic dataset.
# All data is fabricated for hackathon use. No real customer is represented.
#
# The seed data tells a compelling demo story across the full lifecycle:
#   - Requests at every lifecycle stage
#   - Bugs attached to engineering-stage requests
#   - Customer adoption tracking for shipped features
#   - Post-shipment feedback with AI analysis
#   - Linked request chains (original → feedback → new request)
#
# Usage: Called by data_ingester.py on first startup

SEED_CUSTOMERS = [
    {"id": "acct-001", "name": "Meridian AgriTech", "industry": "agriculture", "region": "north_america", "tier": "enterprise", "health": "healthy", "arr": "$75,000", "owner": "Theo Naidoo", "devices": "Field Drone A, Field Drone B, Dock Unit 1"},
    {"id": "acct-002", "name": "Northfall Security Group", "industry": "security", "region": "europe", "tier": "starter", "health": "healthy", "arr": "$0", "owner": "Amara Reyes", "devices": "Patrol Drone 1, Patrol Drone 2, Dock Unit 1, Dock Unit 2"},
    {"id": "acct-003", "name": "Blue Harbor Logistics", "industry": "logistics", "region": "asia_pacific", "tier": "enterprise", "health": "healthy", "arr": "$0", "owner": "Tom Ferreira", "devices": "Yard Drone A, Dock Unit 1"},
    {"id": "acct-006", "name": "Sable Point Surveillance", "industry": "security", "region": "north_america", "tier": "zero", "health": "healthy", "arr": "$120,000", "owner": "Jordan Delacroix", "devices": "Patrol Drone 1, Patrol Drone 2, Dock Unit 1, Dock Unit 2"},
    {"id": "acct-009", "name": "Highline Rail Services", "industry": "rail", "region": "europe", "tier": "zero", "health": "healthy", "arr": "$120,000", "owner": "Priya Duarte", "devices": "Corridor Drone A, Dock Unit 1"},
    {"id": "acct-011", "name": "Pacific Rim Construction", "industry": "construction", "region": "asia_pacific", "tier": "zero", "health": "at_risk", "arr": "$42,000", "owner": "Ravi Osei", "devices": "Site Drone A, Site Drone B, Dock Unit 1"},
    {"id": "acct-013", "name": "Aurora Grid Power", "industry": "energy", "region": "north_america", "tier": "starter", "health": "at_risk", "arr": "$120,000", "owner": "Fatima Vance", "devices": "Line Inspection Drone, Dock Unit 1, Dock Unit 2"},
    {"id": "acct-015", "name": "Vantage Point Media", "industry": "media", "region": "europe", "tier": "zero", "health": "healthy", "arr": "$75,000", "owner": "Theo Novak", "devices": "Capture Drone A, Dock Unit 1"},
    {"id": "acct-026", "name": "Northgate Agriculture", "industry": "agriculture", "region": "europe", "tier": "enterprise", "health": "healthy", "arr": "$75,000", "owner": "Petra Voss", "devices": "Field Drone A, Field Drone B, Dock Unit 1"},
    {"id": "acct-029", "name": "Eastbrook Energy", "industry": "energy", "region": "asia_pacific", "tier": "enterprise", "health": "at_risk", "arr": "$120,000", "owner": "Theo Mbeki", "devices": "Line Inspection Drone, Dock Unit 1, Dock Unit 2"},
    {"id": "acct-032", "name": "Thornfield Construction", "industry": "construction", "region": "europe", "tier": "enterprise", "health": "at_risk", "arr": "$120,000", "owner": "Bram Rutherford", "devices": "Site Drone A, Site Drone B, Dock Unit 1"},
    {"id": "acct-040", "name": "Palisade Telecom", "industry": "telecom", "region": "north_america", "tier": "enterprise", "health": "healthy", "arr": "$75,000", "owner": "Bram Sorensen", "devices": "Tower Inspection Drone, Dock Unit 1"},
    {"id": "acct-047", "name": "Elmswood AgriTech", "industry": "agriculture", "region": "latin_america", "tier": "enterprise", "health": "at_risk", "arr": "$42,000", "owner": "Junko Wexler", "devices": "Field Drone A, Field Drone B, Dock Unit 1"},
    {"id": "acct-050", "name": "Ravenhollow Mining", "industry": "mining", "region": "asia_pacific", "tier": "zero", "health": "healthy", "arr": "$75,000", "owner": "Marcus Carrow", "devices": "Site Survey Drone, Dock Unit 1"},
]


# ═══════════════════════════════════════════════════════════════
# FEEDBACK REQUESTS — Covering every lifecycle stage
# ═══════════════════════════════════════════════════════════════
#
# Demo Story:
#   FR-1001: SHIPPED + ADOPTED — Full lifecycle complete, has post-shipment feedback
#   FR-1002: SHIPPED — Awaiting customer adoption
#   FR-1003: TESTING — Blocked by a bug
#   FR-1004: DEVELOPMENT — In active engineering
#   FR-1005: PRODUCT_REVIEW — Accepted by product, pending engineering
#   FR-1006: NEW — Just triaged, waiting for product review
#   FR-1007: NEW — Duplicate of FR-1006, demonstrates duplicate detection
#   FR-1008: SHIPPED + NEW REQUEST — Post-shipment feedback spawned a linked request
#   FR-1009: DECLINED — Product declined after review
#   FR-1010: STAGING — Almost ready for production
#

SEED_FEEDBACK_REQUESTS = [
    # ── FR-1001: FULL LIFECYCLE COMPLETE (shipped + adopted + feedback received) ──
    {
        "request_id": "FR-1001",
        "customer_id": "acct-001",
        "title": "Offline mission caching for low-connectivity sites",
        "description": "Customer needs missions to be cached locally when connectivity is lost, then synced automatically when connection is restored. Currently, if the site loses internet, the operator cannot start any missions.",
        "raw_input": "Our field sites in rural Montana keep losing internet. When that happens, our operators can't do anything — they can't start missions, they can't even see the mission plan. We need the system to work offline and sync up when internet comes back.",
        "type": "feature_request",
        "priority": "high",
        "owner_team": "product",
        "status": "shipped",
        "product_area": "missions",
        "ai_confidence": 0.96,
        "ai_reasoning": "Customer is describing a concrete connectivity gap that prevents core operations. This is a clear feature request for offline-first mission capability.",
        "source": "meeting",
        "accounts_requesting": "Thornfield Construction, Northgate Agriculture, Hawkridge Security Group, Pacific Rim Construction",
        "mentions": 10,
        "revenue_impact": "$130,614",
        "parent_request_id": None,
    },
    # ── FR-1002: SHIPPED — Awaiting customer adoption ──
    {
        "request_id": "FR-1002",
        "customer_id": "acct-026",
        "title": "Scheduled recurring missions",
        "description": "Allow operators to set up recurring mission schedules (daily, weekly, custom intervals) instead of manually triggering each mission.",
        "raw_input": "Every morning our operator has to manually start the same three missions. It's the same route, same time, every day. Can we just set it to run automatically on a schedule?",
        "type": "feature_request",
        "priority": "high",
        "owner_team": "product",
        "status": "shipped",
        "product_area": "missions",
        "ai_confidence": 0.92,
        "ai_reasoning": "Customer is requesting mission automation via scheduling. This does not exist in the current platform.",
        "source": "support_ticket",
        "accounts_requesting": "Vantage Point Media, Terra Nova Agriculture, Brightwater Events, Northgate Agriculture, Fernwood Events, Highline Rail Services, Sable Point Surveillance",
        "mentions": 10,
        "revenue_impact": "$184,907",
        "parent_request_id": None,
    },
    # ── FR-1003: TESTING — Blocked by a critical bug ──
    {
        "request_id": "FR-1003",
        "customer_id": "acct-040",
        "title": "Custom alert thresholds per device",
        "description": "Allow administrators to set custom alert thresholds (battery level, wind speed, temperature) individually per device instead of using a single global threshold for the entire fleet.",
        "raw_input": "Our tower inspection drone operates in different conditions than our dock unit. The alert threshold for low battery should be 30% for the drone but 15% for the dock. Right now we can only set one global threshold and it doesn't make sense for all our devices.",
        "type": "feature_request",
        "priority": "medium",
        "owner_team": "engineering",
        "status": "testing",
        "product_area": "dashboard",
        "ai_confidence": 0.91,
        "ai_reasoning": "Customer needs device-level granularity for alert configuration. Currently only global thresholds are supported.",
        "source": "meeting",
        "accounts_requesting": "Duskfield Construction, Brambleton Water Management, Palisade Telecom, Timberline Maritime, Cascade Utilities Co, Clearwater Mining",
        "mentions": 6,
        "revenue_impact": "$73,883",
        "parent_request_id": None,
    },
    # ── FR-1004: DEVELOPMENT — In active engineering ──
    {
        "request_id": "FR-1004",
        "customer_id": "acct-029",
        "title": "Cross-account fleet comparison view",
        "description": "Provide a dashboard view that compares fleet health, utilization, and mission completion rates across multiple accounts or sites within an organization.",
        "raw_input": "We manage drones across 4 different sites in the Asia Pacific region. I need to see a single view comparing how each site's fleet is performing — which sites have the most downtime, which drones are underutilized. Right now I have to switch between accounts manually.",
        "type": "feature_request",
        "priority": "medium",
        "owner_team": "product",
        "status": "development",
        "product_area": "fleet",
        "ai_confidence": 0.88,
        "ai_reasoning": "Customer manages multi-site operations and needs aggregate fleet analytics. This is a reporting/dashboard feature request.",
        "source": "meeting",
        "accounts_requesting": "Eastbrook Energy, Frostgate Emergency Response, Highline Rail Services, Redstone Emergency Response, Millbrook Properties, Foxglenn Logistics, Starling Forestry, Ravenhollow Mining",
        "mentions": 9,
        "revenue_impact": "$106,388",
        "parent_request_id": None,
    },
    # ── FR-1005: PRODUCT_REVIEW — Accepted, pending engineering ──
    {
        "request_id": "FR-1005",
        "customer_id": "acct-006",
        "title": "Role-based dashboard widgets",
        "description": "Different user roles (operator, manager, admin) should see different default widgets on their dashboard, tailored to their responsibilities.",
        "raw_input": "Our security managers and patrol operators both log into the same dashboard but they need completely different views. Managers want fleet health and compliance reports. Operators want live drone positions and upcoming missions. Can each role have its own dashboard layout?",
        "type": "feature_request",
        "priority": "high",
        "owner_team": "product",
        "status": "product_review",
        "product_area": "dashboard",
        "ai_confidence": 0.93,
        "ai_reasoning": "Customer needs role-based UI personalization. Different user personas have different information needs.",
        "source": "direct",
        "accounts_requesting": "Vantage Point Media, Longview Conservation Trust, Wildmark Inspection Services, Cinderfield Conservation Trust, Windridge Energy, Fairwind Properties, Thornfield Construction, Driftwood Maritime, Frostgate Emergency Response",
        "mentions": 9,
        "revenue_impact": "$215,932",
        "parent_request_id": None,
    },
    # ── FR-1006: NEW — Just triaged ──
    {
        "request_id": "FR-1006",
        "customer_id": "acct-013",
        "title": "Automatic firmware rollback on failed update",
        "description": "If a firmware update fails or causes the device to malfunction, the system should automatically revert to the previous firmware version without manual intervention.",
        "raw_input": "Last week a firmware update bricked two of our line inspection drones. We had to send a technician to each site to manually flash the old firmware. It took 3 days. The system should automatically roll back if an update fails.",
        "type": "feature_request",
        "priority": "critical",
        "owner_team": "engineering",
        "status": "new",
        "product_area": "fleet",
        "ai_confidence": 0.97,
        "ai_reasoning": "Customer experienced device downtime due to failed firmware update with no automatic recovery. This is a critical reliability feature request.",
        "source": "support_ticket",
        "accounts_requesting": "Pacific Rim Construction, Aurora Grid Power, Vantage Point Media, Blue Harbor Logistics, Southport Logistics",
        "mentions": 5,
        "revenue_impact": "$76,508",
        "parent_request_id": None,
    },
    # ── FR-1007: NEW — Tests duplicate detection (similar to FR-1006) ──
    {
        "request_id": "FR-1007",
        "customer_id": "acct-011",
        "title": "Auto-revert firmware when drone stops responding after update",
        "description": "After applying a firmware update, if the drone becomes unresponsive within 10 minutes, the system should automatically revert to the previous working firmware.",
        "raw_input": "We pushed a firmware update to Site Drone B and it went completely unresponsive. We need some kind of automatic safety net — if the drone doesn't come back online within a few minutes after an update, roll it back automatically.",
        "type": "feature_request",
        "priority": "high",
        "owner_team": "engineering",
        "status": "new",
        "product_area": "fleet",
        "ai_confidence": 0.95,
        "ai_reasoning": "Customer is requesting automatic firmware rollback — functionally identical to FR-1006. This should be flagged as a potential duplicate.",
        "source": "support_ticket",
        "accounts_requesting": "Pacific Rim Construction",
        "mentions": 1,
        "revenue_impact": "$42,000",
        "parent_request_id": None,
    },
    # ── FR-1008: SHIPPED — Has post-shipment feedback that spawned FR-1011 ──
    {
        "request_id": "FR-1008",
        "customer_id": "acct-009",
        "title": "Webhook support for mission completion events",
        "description": "Fire a webhook HTTP callback to a customer-configured URL whenever a mission completes, fails, or is cancelled.",
        "raw_input": "We need our internal dispatch system to know immediately when a corridor inspection mission finishes. Can you send a webhook to our endpoint when a mission completes? We'd also want it for failures and cancellations.",
        "type": "feature_request",
        "priority": "medium",
        "owner_team": "engineering",
        "status": "shipped",
        "product_area": "integrations",
        "ai_confidence": 0.90,
        "ai_reasoning": "Customer is requesting event-driven integration via webhooks. This is a standard integration feature request.",
        "source": "meeting",
        "accounts_requesting": "Meridian AgriTech, Quarrystone Insurance, Aurora Grid Power, Brambleton Water Management, Granite Bay Telecom, Amber Ridge Forestry",
        "mentions": 6,
        "revenue_impact": "$101,680",
        "parent_request_id": None,
    },
    # ── FR-1009: DECLINED — Product declined after review ──
    {
        "request_id": "FR-1009",
        "customer_id": "acct-015",
        "title": "Multi-language support for the operator interface",
        "description": "Localize the operator dashboard and mission control interface into multiple languages (Spanish, French, Portuguese, German).",
        "raw_input": "We have operators in France and Germany who struggle with the English-only interface. Can we get the dashboard translated into French and German at minimum?",
        "type": "feature_request",
        "priority": "low",
        "owner_team": "product",
        "status": "declined",
        "product_area": "other",
        "ai_confidence": 0.85,
        "ai_reasoning": "Customer is requesting UI localization. This is a feature request but may be deprioritized against core platform features.",
        "source": "meeting",
        "accounts_requesting": "Eastbrook Energy, Palisade Telecom, Thornfield Construction, Brambleton Water Management, Fairwind Properties",
        "mentions": 8,
        "revenue_impact": "$143,326",
        "parent_request_id": None,
    },
    # ── FR-1010: STAGING — Almost ready for production ──
    {
        "request_id": "FR-1010",
        "customer_id": "acct-050",
        "title": "Third-party mapping layer integration",
        "description": "Allow customers to overlay their own GIS mapping layers (Esri, Mapbox, custom tile servers) on the mission planning and live monitoring views.",
        "raw_input": "We have our own geological survey maps in Esri format. We need to overlay those on the mission planning screen so our operators can see the mining zones while planning drone routes. The default map doesn't show our site boundaries.",
        "type": "feature_request",
        "priority": "medium",
        "owner_team": "engineering",
        "status": "staging",
        "product_area": "integrations",
        "ai_confidence": 0.89,
        "ai_reasoning": "Customer needs custom GIS layer integration for mission planning. This is a mapping/integration feature request.",
        "source": "meeting",
        "accounts_requesting": "Ravenhollow Mining, Granite Bay Telecom, Clearwater Mining, Pacific Rim Construction, Westfield Security Group, Duskfield Construction, Palisade Telecom",
        "mentions": 7,
        "revenue_impact": "$105,332",
        "parent_request_id": None,
    },
    # ── FR-1011: NEW — Spawned from post-shipment feedback on FR-1008 ──
    {
        "request_id": "FR-1011",
        "customer_id": "acct-009",
        "title": "Webhook retry with exponential backoff on delivery failure",
        "description": "When a webhook delivery fails (endpoint unreachable, timeout, 5xx response), automatically retry with exponential backoff instead of silently dropping the event.",
        "raw_input": "The webhook feature works great for mission completion events, but last Tuesday our endpoint was down for 20 minutes during maintenance and we missed 3 mission completion events entirely. The system just dropped them. We need automatic retries with backoff so we don't lose events.",
        "type": "feature_request",
        "priority": "high",
        "owner_team": "engineering",
        "status": "new",
        "product_area": "integrations",
        "ai_confidence": 0.89,
        "ai_reasoning": "Customer is requesting webhook delivery reliability improvements. This is a new requirement not covered by the shipped webhook feature (FR-1008). It extends the existing integration with retry/reliability semantics.",
        "source": "direct",
        "accounts_requesting": "Highline Rail Services",
        "mentions": 1,
        "revenue_impact": "$120,000",
        "parent_request_id": "FR-1008",
    },
]


# ═══════════════════════════════════════════════════════════════
# LIFECYCLE EVENTS — Timeline for each request
# ═══════════════════════════════════════════════════════════════

SEED_LIFECYCLE_EVENTS = [
    # --- FR-1001: Full lifecycle (new → shipped) ---
    {"request_id": "FR-1001", "stage": "new",             "action": "created",   "actor": "AI Triage",         "notes": "AI classified as Feature Request with 96% confidence. Routed to Product.", "started_at": "2026-05-10 09:00:00", "ended_at": "2026-05-10 09:00:00"},
    {"request_id": "FR-1001", "stage": "product_review",   "action": "started",   "actor": "Petra Voss",        "notes": "Product accepted request. High demand across 4 enterprise accounts.", "started_at": "2026-05-12 14:00:00", "ended_at": "2026-05-15 10:00:00"},
    {"request_id": "FR-1001", "stage": "product_review",   "action": "completed", "actor": "Petra Voss",        "notes": "Approved for Q3 development. Assigned to Platform team.", "started_at": "2026-05-15 10:00:00", "ended_at": "2026-05-15 10:00:00"},
    {"request_id": "FR-1001", "stage": "development",      "action": "started",   "actor": "Engineering",       "notes": "Development sprint started. 2-week estimate.", "started_at": "2026-05-20 09:00:00", "ended_at": "2026-06-03 17:00:00"},
    {"request_id": "FR-1001", "stage": "development",      "action": "completed", "actor": "Engineering",       "notes": "Core offline caching implemented. Local mission store + sync engine.", "started_at": "2026-06-03 17:00:00", "ended_at": "2026-06-03 17:00:00"},
    {"request_id": "FR-1001", "stage": "testing",          "action": "started",   "actor": "QA",                "notes": "Integration testing with simulated connectivity loss.", "started_at": "2026-06-04 09:00:00", "ended_at": "2026-06-10 17:00:00"},
    {"request_id": "FR-1001", "stage": "testing",          "action": "completed", "actor": "QA",                "notes": "All test cases passed. Edge case with large mission files resolved.", "started_at": "2026-06-10 17:00:00", "ended_at": "2026-06-10 17:00:00"},
    {"request_id": "FR-1001", "stage": "staging",          "action": "started",   "actor": "DevOps",            "notes": "Deployed to staging environment.", "started_at": "2026-06-11 09:00:00", "ended_at": "2026-06-13 12:00:00"},
    {"request_id": "FR-1001", "stage": "production",       "action": "started",   "actor": "DevOps",            "notes": "Rolled out to production. Feature flag enabled for beta accounts.", "started_at": "2026-06-14 09:00:00", "ended_at": "2026-06-14 09:00:00"},
    {"request_id": "FR-1001", "stage": "shipped",          "action": "completed", "actor": "Product",           "notes": "Feature shipped to all requesting accounts. Release notes published.", "started_at": "2026-06-18 09:00:00", "ended_at": "2026-06-18 09:00:00"},

    # --- FR-1002: Shipped, awaiting adoption ---
    {"request_id": "FR-1002", "stage": "new",             "action": "created",   "actor": "AI Triage",         "notes": "AI classified as Feature Request. High demand — 10 mentions.", "started_at": "2026-04-15 11:00:00", "ended_at": "2026-04-15 11:00:00"},
    {"request_id": "FR-1002", "stage": "product_review",   "action": "completed", "actor": "Product",           "notes": "Approved. Highest revenue impact feature in Q2 pipeline.", "started_at": "2026-04-18 09:00:00", "ended_at": "2026-04-22 09:00:00"},
    {"request_id": "FR-1002", "stage": "development",      "action": "completed", "actor": "Engineering",       "notes": "Scheduling engine and recurring mission worker implemented.", "started_at": "2026-04-25 09:00:00", "ended_at": "2026-05-15 17:00:00"},
    {"request_id": "FR-1002", "stage": "testing",          "action": "completed", "actor": "QA",                "notes": "Tested daily, weekly, and custom interval schedules.", "started_at": "2026-05-16 09:00:00", "ended_at": "2026-05-23 17:00:00"},
    {"request_id": "FR-1002", "stage": "staging",          "action": "completed", "actor": "DevOps",            "notes": "Staging validation complete.", "started_at": "2026-05-24 09:00:00", "ended_at": "2026-05-26 12:00:00"},
    {"request_id": "FR-1002", "stage": "production",       "action": "completed", "actor": "DevOps",            "notes": "Production deployment successful.", "started_at": "2026-05-27 09:00:00", "ended_at": "2026-05-27 14:00:00"},
    {"request_id": "FR-1002", "stage": "shipped",          "action": "completed", "actor": "Product",           "notes": "Shipped to requesting accounts. Awaiting adoption tracking.", "started_at": "2026-06-01 09:00:00", "ended_at": "2026-06-01 09:00:00"},

    # --- FR-1003: Testing — blocked by bug ---
    {"request_id": "FR-1003", "stage": "new",             "action": "created",   "actor": "AI Triage",         "notes": "AI classified as Feature Request. 91% confidence.", "started_at": "2026-06-01 10:00:00", "ended_at": "2026-06-01 10:00:00"},
    {"request_id": "FR-1003", "stage": "product_review",   "action": "completed", "actor": "Product",           "notes": "Approved for development.", "started_at": "2026-06-03 09:00:00", "ended_at": "2026-06-05 09:00:00"},
    {"request_id": "FR-1003", "stage": "development",      "action": "completed", "actor": "Engineering",       "notes": "Per-device threshold configuration UI + backend implemented.", "started_at": "2026-06-08 09:00:00", "ended_at": "2026-06-25 17:00:00"},
    {"request_id": "FR-1003", "stage": "testing",          "action": "started",   "actor": "QA",                "notes": "Testing started. BUG-001 discovered — threshold not persisting after device reboot.", "started_at": "2026-06-26 09:00:00", "ended_at": None},
    {"request_id": "FR-1003", "stage": "testing",          "action": "blocked",   "actor": "QA",                "notes": "Blocked by BUG-001 (High). Custom thresholds reset to global defaults after device power cycle.", "started_at": "2026-07-02 14:00:00", "ended_at": None},

    # --- FR-1004: Development ---
    {"request_id": "FR-1004", "stage": "new",             "action": "created",   "actor": "AI Triage",         "notes": "AI classified as Feature Request. Multi-site fleet comparison.", "started_at": "2026-07-01 09:00:00", "ended_at": "2026-07-01 09:00:00"},
    {"request_id": "FR-1004", "stage": "product_review",   "action": "completed", "actor": "Product",           "notes": "Approved. 9 accounts requesting. High cross-account value.", "started_at": "2026-07-05 09:00:00", "ended_at": "2026-07-10 09:00:00"},
    {"request_id": "FR-1004", "stage": "development",      "action": "started",   "actor": "Engineering",       "notes": "Sprint started. Estimated 3 weeks for cross-account data aggregation engine.", "started_at": "2026-07-15 09:00:00", "ended_at": None},

    # --- FR-1005: Product Review ---
    {"request_id": "FR-1005", "stage": "new",             "action": "created",   "actor": "AI Triage",         "notes": "AI classified as Feature Request. 93% confidence. 9 accounts requesting.", "started_at": "2026-08-01 09:00:00", "ended_at": "2026-08-01 09:00:00"},
    {"request_id": "FR-1005", "stage": "product_review",   "action": "started",   "actor": "Product",           "notes": "Under product review. High revenue impact ($215K). Scoping widget framework requirements.", "started_at": "2026-08-05 09:00:00", "ended_at": None},

    # --- FR-1006: New ---
    {"request_id": "FR-1006", "stage": "new",             "action": "created",   "actor": "AI Triage",         "notes": "AI classified as Feature Request. Critical priority. 97% confidence. Slack notification sent to #feature-requests.", "started_at": "2026-08-10 14:30:00", "ended_at": None},

    # --- FR-1008: Shipped (with post-shipment feedback) ---
    {"request_id": "FR-1008", "stage": "new",             "action": "created",   "actor": "AI Triage",         "notes": "AI classified as Feature Request.", "started_at": "2026-03-10 09:00:00", "ended_at": "2026-03-10 09:00:00"},
    {"request_id": "FR-1008", "stage": "product_review",   "action": "completed", "actor": "Product",           "notes": "Approved.", "started_at": "2026-03-12 09:00:00", "ended_at": "2026-03-14 09:00:00"},
    {"request_id": "FR-1008", "stage": "development",      "action": "completed", "actor": "Engineering",       "notes": "Webhook dispatch system implemented.", "started_at": "2026-03-18 09:00:00", "ended_at": "2026-04-05 17:00:00"},
    {"request_id": "FR-1008", "stage": "testing",          "action": "completed", "actor": "QA",                "notes": "Webhook delivery tested.", "started_at": "2026-04-07 09:00:00", "ended_at": "2026-04-11 17:00:00"},
    {"request_id": "FR-1008", "stage": "staging",          "action": "completed", "actor": "DevOps",            "notes": "Staging OK.", "started_at": "2026-04-12 09:00:00", "ended_at": "2026-04-13 12:00:00"},
    {"request_id": "FR-1008", "stage": "production",       "action": "completed", "actor": "DevOps",            "notes": "Production deployed.", "started_at": "2026-04-14 09:00:00", "ended_at": "2026-04-14 14:00:00"},
    {"request_id": "FR-1008", "stage": "shipped",          "action": "completed", "actor": "Product",           "notes": "Shipped. Webhooks available for all accounts.", "started_at": "2026-04-18 09:00:00", "ended_at": "2026-04-18 09:00:00"},

    # --- FR-1010: Staging ---
    {"request_id": "FR-1010", "stage": "new",             "action": "created",   "actor": "AI Triage",         "notes": "AI classified as Feature Request.", "started_at": "2026-05-01 09:00:00", "ended_at": "2026-05-01 09:00:00"},
    {"request_id": "FR-1010", "stage": "product_review",   "action": "completed", "actor": "Product",           "notes": "Approved.", "started_at": "2026-05-05 09:00:00", "ended_at": "2026-05-08 09:00:00"},
    {"request_id": "FR-1010", "stage": "development",      "action": "completed", "actor": "Engineering",       "notes": "Map layer API + tile renderer implemented.", "started_at": "2026-05-12 09:00:00", "ended_at": "2026-06-20 17:00:00"},
    {"request_id": "FR-1010", "stage": "testing",          "action": "completed", "actor": "QA",                "notes": "Tested with Esri, Mapbox, and custom tile servers.", "started_at": "2026-06-23 09:00:00", "ended_at": "2026-07-05 17:00:00"},
    {"request_id": "FR-1010", "stage": "staging",          "action": "started",   "actor": "DevOps",            "notes": "Deployed to staging. Performance testing with large tile layers in progress.", "started_at": "2026-07-08 09:00:00", "ended_at": None},

    # --- FR-1011: New (spawned from FR-1008 post-shipment feedback) ---
    {"request_id": "FR-1011", "stage": "new",             "action": "created",   "actor": "AI Feedback Analysis", "notes": "AI detected new requirement from post-shipment feedback on FR-1008. 89% confidence this is a distinct feature request. Slack notification sent.", "started_at": "2026-08-12 11:00:00", "ended_at": None},
]


# ═══════════════════════════════════════════════════════════════
# BUGS — Attached to requests in engineering
# ═══════════════════════════════════════════════════════════════

SEED_BUGS = [
    # Blocking bug on FR-1003 (Testing stage)
    {
        "bug_id": "BUG-001",
        "request_id": "FR-1003",
        "title": "Custom alert thresholds reset to global defaults after device power cycle",
        "severity": "high",
        "status": "open",
        "assigned_to": "Engineering — Platform Team",
        "is_blocking": True,
        "created_at": "2026-07-02 14:00:00",
        "resolved_at": None,
    },
    # Resolved bug from FR-1001's testing phase
    {
        "bug_id": "BUG-002",
        "request_id": "FR-1001",
        "title": "Cached missions fail to sync when file size exceeds 200MB",
        "severity": "medium",
        "status": "closed",
        "assigned_to": "Engineering — Platform Team",
        "is_blocking": False,
        "created_at": "2026-06-06 10:00:00",
        "resolved_at": "2026-06-08 16:00:00",
    },
    # Non-blocking bug on FR-1004 (Development stage)
    {
        "bug_id": "BUG-003",
        "request_id": "FR-1004",
        "title": "Fleet comparison chart renders incorrectly when one account has zero missions",
        "severity": "low",
        "status": "in_progress",
        "assigned_to": "Engineering — Frontend Team",
        "is_blocking": False,
        "created_at": "2026-08-01 11:00:00",
        "resolved_at": None,
    },
]


# ═══════════════════════════════════════════════════════════════
# CUSTOMER ADOPTION — Post-shipment tracking
# ═══════════════════════════════════════════════════════════════

SEED_CUSTOMER_ADOPTION = [
    # FR-1001: Fully adopted — customer has given feedback
    {
        "request_id": "FR-1001",
        "feature_shipped": True,
        "demo_given": True,
        "customer_tried": True,
        "feedback_received": True,
        "shipped_at": "2026-06-18 09:00:00",
        "demo_at": "2026-06-22 14:00:00",
        "tried_at": "2026-07-01 09:00:00",
        "feedback_at": "2026-07-15 11:00:00",
    },
    # FR-1002: Shipped, demo given, not yet tried
    {
        "request_id": "FR-1002",
        "feature_shipped": True,
        "demo_given": True,
        "customer_tried": False,
        "feedback_received": False,
        "shipped_at": "2026-06-01 09:00:00",
        "demo_at": "2026-06-10 14:00:00",
        "tried_at": None,
        "feedback_at": None,
    },
    # FR-1008: Shipped, adopted, feedback received (spawned FR-1011)
    {
        "request_id": "FR-1008",
        "feature_shipped": True,
        "demo_given": True,
        "customer_tried": True,
        "feedback_received": True,
        "shipped_at": "2026-04-18 09:00:00",
        "demo_at": "2026-04-25 14:00:00",
        "tried_at": "2026-05-05 09:00:00",
        "feedback_at": "2026-08-12 11:00:00",
    },
]


# ═══════════════════════════════════════════════════════════════
# CUSTOMER FEEDBACK — Post-shipment feedback with AI analysis
# ═══════════════════════════════════════════════════════════════

SEED_CUSTOMER_FEEDBACK = [
    # FR-1001: Positive feedback (normal, not a new request)
    {
        "request_id": "FR-1001",
        "feedback_text": "The offline caching works really well. Our operators in Montana can now plan and start missions even when the satellite internet drops. The sync happens automatically when we're back online. Only minor thing — it would be nice to see a sync status indicator on the dashboard so we know if there's pending data to upload.",
        "sentiment": "positive",
        "is_new_request": False,
        "linked_request_id": None,
        "ai_confidence": 0.82,
        "ai_reasoning": "Customer is expressing satisfaction with the shipped feature. The sync status indicator mention is a minor UX suggestion within the scope of the existing feature, not a distinct new requirement.",
        "created_at": "2026-07-15 11:00:00",
    },
    # FR-1008: Feedback that IS a new request (spawned FR-1011)
    {
        "request_id": "FR-1008",
        "feedback_text": "The webhook feature works great for mission completion events, but last Tuesday our endpoint was down for 20 minutes during maintenance and we missed 3 mission completion events entirely. The system just dropped them with no retry. We need automatic retries with exponential backoff so we don't lose events when our endpoint is temporarily unavailable.",
        "sentiment": "neutral",
        "is_new_request": True,
        "linked_request_id": "FR-1011",
        "ai_confidence": 0.89,
        "ai_reasoning": "Customer is requesting webhook delivery reliability with retry/backoff semantics. This is a distinct new requirement not covered by the shipped webhook feature (FR-1008), which only provides fire-and-forget delivery. The request extends the existing integration with reliability guarantees.",
        "created_at": "2026-08-12 11:00:00",
    },
]


# ═══════════════════════════════════════════════════════════════
# RELATED REQUESTS — Linked request chains
# ═══════════════════════════════════════════════════════════════

SEED_RELATED_REQUESTS = [
    # FR-1011 was spawned from FR-1008's post-shipment feedback
    {
        "source_request_id": "FR-1008",
        "linked_request_id": "FR-1011",
        "relationship": "spawned_from",
        "created_at": "2026-08-12 11:00:00",
    },
    # FR-1007 is a duplicate of FR-1006
    {
        "source_request_id": "FR-1006",
        "linked_request_id": "FR-1007",
        "relationship": "duplicate_of",
        "created_at": "2026-08-10 15:00:00",
    },
]


# ═══════════════════════════════════════════════════════════════
# SLACK NOTIFICATIONS — Audit log of Slack messages sent
# ═══════════════════════════════════════════════════════════════

SEED_SLACK_NOTIFICATIONS = [
    {
        "request_id": "FR-1006",
        "notification_type": "new_request",
        "query_text": "Last week a firmware update bricked two of our line inspection drones. We had to send a technician to each site to manually flash the old firmware. It took 3 days. The system should automatically roll back if an update fails.",
        "ai_summary": "New Feature Request: Automatic firmware rollback on failed update. Critical priority. 5 accounts requesting. Revenue impact: $76,508. No existing match found (closest: 'Bulk device firmware scheduling' at 38% similarity).",
        "product_area": "fleet",
        "slack_response": "ok",
        "sent_at": "2026-08-10 14:31:00",
    },
    {
        "request_id": "FR-1011",
        "notification_type": "new_request",
        "query_text": "The webhook feature works great for mission completion events, but last Tuesday our endpoint was down for 20 minutes and we missed 3 events. We need automatic retries.",
        "ai_summary": "New Feature Request spawned from post-shipment feedback on FR-1008 (Webhook support). Title: Webhook retry with exponential backoff. High priority. Linked to parent FR-1008.",
        "product_area": "integrations",
        "slack_response": "ok",
        "sent_at": "2026-08-12 11:01:00",
    },
]


# ═══════════════════════════════════════════════════════════════
# DEMO CHAT MESSAGES — Sample customer queries for the chat widget
# ═══════════════════════════════════════════════════════════════
# These simulate what customers might type in the website chat widget.
# Used for testing the search/intake flow.

DEMO_CUSTOMER_QUERIES = [
    # Should MATCH FR-1002 (Scheduled recurring missions)
    {
        "query": "Is there a way to set up automatic daily missions? We fly the same routes every morning and it's tedious to start them manually each time.",
        "expected_match": "FR-1002",
        "expected_action": "return_match",
    },
    # Should MATCH FR-1001 (Offline mission caching)
    {
        "query": "Our site loses internet frequently. Can the drones still operate when we're offline?",
        "expected_match": "FR-1001",
        "expected_action": "return_match",
    },
    # Should NOT match — genuinely new → Slack notification
    {
        "query": "We need the drone to automatically return to dock and cancel the mission if it detects wind speeds above 40 km/h during flight.",
        "expected_match": None,
        "expected_action": "slack_notification",
    },
    # Should MATCH FR-1003 (Custom alert thresholds per device)
    {
        "query": "Can we set different battery alert levels for different drones? Some of our drones operate in cold weather and drain faster.",
        "expected_match": "FR-1003",
        "expected_action": "return_match",
    },
    # Should NOT match — genuinely new → Slack notification
    {
        "query": "We want to integrate our drone fleet data with our SAP ERP system for automated asset tracking and maintenance scheduling.",
        "expected_match": None,
        "expected_action": "slack_notification",
    },
    # Should MATCH FR-1005 (Role-based dashboard widgets)
    {
        "query": "Our managers and field operators need different dashboard views. Is there a way to customize what each role sees?",
        "expected_match": "FR-1005",
        "expected_action": "return_match",
    },
    # Should detect as DUPLICATE of FR-1006 (same as FR-1007)
    {
        "query": "After the latest firmware push, one of our drones went offline and we had to physically go to the site to fix it. Can the firmware auto-rollback if something goes wrong?",
        "expected_match": "FR-1006",
        "expected_action": "return_match",
    },
    # Should MATCH FR-1010 (Third-party mapping)
    {
        "query": "We use Esri for our site maps. Can we load our own map layers into the mission planning screen?",
        "expected_match": "FR-1010",
        "expected_action": "return_match",
    },
]
