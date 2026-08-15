"""
FeedbackOS — SQLite Database Layer
Schema definition and CRUD operations for all core entities.
"""
import sqlite3
import json
from datetime import datetime
from backend.config import SQLITE_DB_PATH

LIFECYCLE_STAGES = [
    "new", "product_review", "development", "testing",
    "staging", "production", "shipped", "adopted", "closed"
]


def get_conn():
    """Get a SQLite connection with row factory."""
    conn = sqlite3.connect(SQLITE_DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    return conn


def init_db():
    """Create all tables if they don't exist."""
    conn = get_conn()
    c = conn.cursor()

    c.executescript("""
        CREATE TABLE IF NOT EXISTS customers (
            id              TEXT PRIMARY KEY,
            name            TEXT NOT NULL,
            industry        TEXT,
            region          TEXT,
            tier            TEXT,
            health          TEXT,
            arr             TEXT,
            owner           TEXT,
            devices         TEXT
        );

        CREATE TABLE IF NOT EXISTS feedback_requests (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            request_id      TEXT UNIQUE NOT NULL,
            customer_id     TEXT,
            title           TEXT NOT NULL,
            description     TEXT,
            raw_input       TEXT,
            type            TEXT NOT NULL DEFAULT 'feature_request',
            priority        TEXT DEFAULT 'medium',
            owner_team      TEXT DEFAULT 'product',
            status          TEXT DEFAULT 'new',
            product_area    TEXT,
            ai_confidence   REAL,
            ai_reasoning    TEXT,
            source          TEXT,
            accounts_requesting TEXT,
            mentions        INTEGER DEFAULT 0,
            revenue_impact  TEXT,
            parent_request_id TEXT,
            created_at      DATETIME DEFAULT CURRENT_TIMESTAMP,
            updated_at      DATETIME DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS lifecycle_events (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            request_id      TEXT NOT NULL,
            stage           TEXT NOT NULL,
            action          TEXT,
            actor           TEXT,
            notes           TEXT,
            started_at      DATETIME DEFAULT CURRENT_TIMESTAMP,
            ended_at        DATETIME
        );

        CREATE TABLE IF NOT EXISTS bugs (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            bug_id          TEXT UNIQUE NOT NULL,
            request_id      TEXT,
            title           TEXT NOT NULL,
            severity        TEXT DEFAULT 'medium',
            status          TEXT DEFAULT 'open',
            assigned_to     TEXT,
            is_blocking     INTEGER DEFAULT 0,
            created_at      DATETIME DEFAULT CURRENT_TIMESTAMP,
            resolved_at     DATETIME
        );

        CREATE TABLE IF NOT EXISTS customer_adoption (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            request_id      TEXT NOT NULL UNIQUE,
            feature_shipped INTEGER DEFAULT 0,
            demo_given      INTEGER DEFAULT 0,
            customer_tried  INTEGER DEFAULT 0,
            feedback_received INTEGER DEFAULT 0,
            shipped_at      DATETIME,
            demo_at         DATETIME,
            tried_at        DATETIME,
            feedback_at     DATETIME
        );

        CREATE TABLE IF NOT EXISTS customer_feedback (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            request_id      TEXT NOT NULL,
            feedback_text   TEXT NOT NULL,
            sentiment       TEXT,
            is_new_request  INTEGER DEFAULT 0,
            linked_request_id TEXT,
            ai_confidence   REAL,
            ai_reasoning    TEXT,
            created_at      DATETIME DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS related_requests (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            source_request_id TEXT NOT NULL,
            linked_request_id TEXT NOT NULL,
            relationship    TEXT,
            created_at      DATETIME DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS slack_notifications (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            request_id      TEXT,
            notification_type TEXT,
            query_text      TEXT,
            ai_summary      TEXT,
            product_area    TEXT,
            slack_response  TEXT,
            sent_at         DATETIME DEFAULT CURRENT_TIMESTAMP
        );
    """)

    conn.commit()
    conn.close()


def row_to_dict(row):
    """Convert a sqlite3.Row to a plain dict."""
    if row is None:
        return None
    return dict(row)


def rows_to_list(rows):
    """Convert a list of sqlite3.Row objects to a list of dicts."""
    return [dict(r) for r in rows]


# ─── Customers ────────────────────────────────────────────

def insert_customer(data: dict):
    conn = get_conn()
    conn.execute(
        """INSERT OR IGNORE INTO customers (id, name, industry, region, tier, health, arr, owner, devices)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        (data["id"], data["name"], data.get("industry"), data.get("region"),
         data.get("tier"), data.get("health"), data.get("arr"),
         data.get("owner"), data.get("devices"))
    )
    conn.commit()
    conn.close()


def get_all_customers():
    conn = get_conn()
    rows = conn.execute("SELECT * FROM customers ORDER BY name").fetchall()
    conn.close()
    return rows_to_list(rows)


# ─── Feedback Requests ────────────────────────────────────

def get_next_request_id():
    """Generate the next FR-XXXX id."""
    conn = get_conn()
    row = conn.execute(
        "SELECT request_id FROM feedback_requests ORDER BY id DESC LIMIT 1"
    ).fetchone()
    conn.close()
    if row is None:
        return "FR-1001"
    num = int(row["request_id"].split("-")[1]) + 1
    return f"FR-{num}"


def insert_feedback_request(data: dict):
    conn = get_conn()
    conn.execute(
        """INSERT OR IGNORE INTO feedback_requests
           (request_id, customer_id, title, description, raw_input, type,
            priority, owner_team, status, product_area, ai_confidence,
            ai_reasoning, source, accounts_requesting, mentions,
            revenue_impact, parent_request_id, created_at)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        (data["request_id"], data.get("customer_id"), data["title"],
         data.get("description"), data.get("raw_input"), data["type"],
         data.get("priority", "medium"), data.get("owner_team", "product"),
         data.get("status", "new"), data.get("product_area"),
         data.get("ai_confidence"), data.get("ai_reasoning"),
         data.get("source"), data.get("accounts_requesting"),
         data.get("mentions", 0), data.get("revenue_impact"),
         data.get("parent_request_id"),
         data.get("created_at", datetime.now().isoformat()))
    )
    conn.commit()
    conn.close()


def get_all_requests(status=None, req_type=None, team=None, product_area=None):
    conn = get_conn()
    query = "SELECT * FROM feedback_requests WHERE 1=1"
    params = []
    if status:
        query += " AND status = ?"
        params.append(status)
    if req_type:
        query += " AND type = ?"
        params.append(req_type)
    if team:
        query += " AND owner_team = ?"
        params.append(team)
    if product_area:
        query += " AND product_area = ?"
        params.append(product_area)
    query += " ORDER BY created_at DESC"
    rows = conn.execute(query, params).fetchall()
    conn.close()
    return rows_to_list(rows)


def get_request_by_id(request_id: str):
    conn = get_conn()
    row = conn.execute(
        "SELECT * FROM feedback_requests WHERE request_id = ?", (request_id,)
    ).fetchone()
    conn.close()
    return row_to_dict(row)


def update_request_status(request_id: str, new_status: str, actor: str = "System"):
    """Move a request to a new lifecycle stage."""
    now = datetime.now().isoformat()
    conn = get_conn()

    conn.execute(
        "UPDATE feedback_requests SET status = ?, updated_at = ? WHERE request_id = ?",
        (new_status, now, request_id)
    )

    # Close previous lifecycle event
    conn.execute(
        """UPDATE lifecycle_events SET ended_at = ?
           WHERE request_id = ? AND ended_at IS NULL""",
        (now, request_id)
    )

    # Create new lifecycle event
    conn.execute(
        """INSERT INTO lifecycle_events (request_id, stage, action, actor, started_at)
           VALUES (?, ?, 'started', ?, ?)""",
        (request_id, new_status, actor, now)
    )

    conn.commit()
    conn.close()


def get_request_detail(request_id: str):
    """Get full request detail with all related data."""
    conn = get_conn()

    request = row_to_dict(conn.execute(
        "SELECT * FROM feedback_requests WHERE request_id = ?", (request_id,)
    ).fetchone())
    if not request:
        conn.close()
        return None

    # Lifecycle events
    events = rows_to_list(conn.execute(
        "SELECT * FROM lifecycle_events WHERE request_id = ? ORDER BY started_at",
        (request_id,)
    ).fetchall())

    # Bugs
    bugs = rows_to_list(conn.execute(
        "SELECT * FROM bugs WHERE request_id = ? ORDER BY created_at",
        (request_id,)
    ).fetchall())

    # Adoption
    adoption = row_to_dict(conn.execute(
        "SELECT * FROM customer_adoption WHERE request_id = ?", (request_id,)
    ).fetchone())

    # Customer feedback
    feedback = rows_to_list(conn.execute(
        "SELECT * FROM customer_feedback WHERE request_id = ? ORDER BY created_at",
        (request_id,)
    ).fetchall())

    # Related requests
    related = rows_to_list(conn.execute(
        """SELECT rr.*, fr.title, fr.status, fr.type
           FROM related_requests rr
           JOIN feedback_requests fr ON fr.request_id = rr.linked_request_id
           WHERE rr.source_request_id = ?
           UNION
           SELECT rr.*, fr.title, fr.status, fr.type
           FROM related_requests rr
           JOIN feedback_requests fr ON fr.request_id = rr.source_request_id
           WHERE rr.linked_request_id = ?""",
        (request_id, request_id)
    ).fetchall())

    # Customer info
    customer = None
    if request.get("customer_id"):
        customer = row_to_dict(conn.execute(
            "SELECT * FROM customers WHERE id = ?", (request["customer_id"],)
        ).fetchone())

    conn.close()

    return {
        "request": request,
        "lifecycle_events": events,
        "bugs": bugs,
        "adoption": adoption,
        "feedback": feedback,
        "related_requests": related,
        "customer": customer,
    }


# ─── Lifecycle Events ─────────────────────────────────────

def insert_lifecycle_event(data: dict):
    conn = get_conn()
    conn.execute(
        """INSERT INTO lifecycle_events (request_id, stage, action, actor, notes, started_at, ended_at)
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (data["request_id"], data["stage"], data.get("action"),
         data.get("actor"), data.get("notes"),
         data.get("started_at", datetime.now().isoformat()),
         data.get("ended_at"))
    )
    conn.commit()
    conn.close()


# ─── Bugs ─────────────────────────────────────────────────

def get_next_bug_id():
    conn = get_conn()
    row = conn.execute("SELECT bug_id FROM bugs ORDER BY id DESC LIMIT 1").fetchone()
    conn.close()
    if row is None:
        return "BUG-001"
    num = int(row["bug_id"].split("-")[1]) + 1
    return f"BUG-{num:03d}"


def insert_bug(data: dict):
    conn = get_conn()
    conn.execute(
        """INSERT OR IGNORE INTO bugs (bug_id, request_id, title, severity, status, assigned_to, is_blocking, created_at, resolved_at)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        (data["bug_id"], data.get("request_id"), data["title"],
         data.get("severity", "medium"), data.get("status", "open"),
         data.get("assigned_to"), data.get("is_blocking", False),
         data.get("created_at", datetime.now().isoformat()),
         data.get("resolved_at"))
    )
    conn.commit()
    conn.close()


def update_bug_status(bug_id: str, status: str):
    now = datetime.now().isoformat()
    conn = get_conn()
    resolved = now if status in ("resolved", "closed") else None
    conn.execute(
        "UPDATE bugs SET status = ?, resolved_at = COALESCE(?, resolved_at) WHERE bug_id = ?",
        (status, resolved, bug_id)
    )
    conn.commit()
    conn.close()


# ─── Customer Adoption ────────────────────────────────────

def upsert_adoption(data: dict):
    conn = get_conn()
    conn.execute(
        """INSERT INTO customer_adoption (request_id, feature_shipped, demo_given, customer_tried, feedback_received, shipped_at, demo_at, tried_at, feedback_at)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
           ON CONFLICT(request_id) DO UPDATE SET
               feature_shipped = COALESCE(excluded.feature_shipped, feature_shipped),
               demo_given = COALESCE(excluded.demo_given, demo_given),
               customer_tried = COALESCE(excluded.customer_tried, customer_tried),
               feedback_received = COALESCE(excluded.feedback_received, feedback_received),
               shipped_at = COALESCE(excluded.shipped_at, shipped_at),
               demo_at = COALESCE(excluded.demo_at, demo_at),
               tried_at = COALESCE(excluded.tried_at, tried_at),
               feedback_at = COALESCE(excluded.feedback_at, feedback_at)""",
        (data["request_id"], data.get("feature_shipped", False),
         data.get("demo_given", False), data.get("customer_tried", False),
         data.get("feedback_received", False), data.get("shipped_at"),
         data.get("demo_at"), data.get("tried_at"), data.get("feedback_at"))
    )
    conn.commit()
    conn.close()


# ─── Customer Feedback ────────────────────────────────────

def insert_customer_feedback(data: dict):
    conn = get_conn()
    conn.execute(
        """INSERT INTO customer_feedback (request_id, feedback_text, sentiment, is_new_request, linked_request_id, ai_confidence, ai_reasoning, created_at)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
        (data["request_id"], data["feedback_text"], data.get("sentiment"),
         data.get("is_new_request", False), data.get("linked_request_id"),
         data.get("ai_confidence"), data.get("ai_reasoning"),
         data.get("created_at", datetime.now().isoformat()))
    )
    conn.commit()
    conn.close()


# ─── Related Requests ─────────────────────────────────────

def insert_related_request(data: dict):
    conn = get_conn()
    conn.execute(
        """INSERT INTO related_requests (source_request_id, linked_request_id, relationship, created_at)
           VALUES (?, ?, ?, ?)""",
        (data["source_request_id"], data["linked_request_id"],
         data.get("relationship", "related_to"),
         data.get("created_at", datetime.now().isoformat()))
    )
    conn.commit()
    conn.close()


# ─── Slack Notifications ──────────────────────────────────

def insert_slack_notification(data: dict):
    conn = get_conn()
    conn.execute(
        """INSERT INTO slack_notifications (request_id, notification_type, query_text, ai_summary, product_area, slack_response, sent_at)
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (data.get("request_id"), data.get("notification_type"),
         data.get("query_text"), data.get("ai_summary"),
         data.get("product_area"), data.get("slack_response"),
         data.get("sent_at", datetime.now().isoformat()))
    )
    conn.commit()
    conn.close()


# ─── Dashboard Stats ──────────────────────────────────────

def get_dashboard_stats():
    conn = get_conn()

    # Counts by status
    status_counts = {}
    for stage in LIFECYCLE_STAGES:
        row = conn.execute(
            "SELECT COUNT(*) as count FROM feedback_requests WHERE status = ?", (stage,)
        ).fetchone()
        status_counts[stage] = row["count"]

    # Total
    total = conn.execute("SELECT COUNT(*) as count FROM feedback_requests").fetchone()["count"]

    # Recent events (last 10)
    recent_events = rows_to_list(conn.execute(
        """SELECT le.*, fr.title as request_title
           FROM lifecycle_events le
           JOIN feedback_requests fr ON fr.request_id = le.request_id
           ORDER BY le.started_at DESC LIMIT 10"""
    ).fetchall())

    # Attention required: requests with blocking bugs
    blocked = rows_to_list(conn.execute(
        """SELECT fr.*, b.bug_id, b.title as bug_title, b.severity
           FROM feedback_requests fr
           JOIN bugs b ON b.request_id = fr.request_id
           WHERE b.is_blocking = 1 AND b.status NOT IN ('resolved', 'closed')"""
    ).fetchall())

    # Shipped but not adopted
    stale_shipped = rows_to_list(conn.execute(
        """SELECT fr.*
           FROM feedback_requests fr
           LEFT JOIN customer_adoption ca ON ca.request_id = fr.request_id
           WHERE fr.status = 'shipped'
           AND (ca.customer_tried IS NULL OR ca.customer_tried = 0)"""
    ).fetchall())

    conn.close()

    return {
        "total": total,
        "status_counts": status_counts,
        "recent_events": recent_events,
        "blocked_requests": blocked,
        "stale_shipped": stale_shipped,
    }


def get_request_count():
    """Return total number of feedback requests."""
    conn = get_conn()
    count = conn.execute("SELECT COUNT(*) as c FROM feedback_requests").fetchone()["c"]
    conn.close()
    return count
