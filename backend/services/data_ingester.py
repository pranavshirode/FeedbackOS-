"""
FeedbackOS — Data Ingester
Parses synthetic dataset markdown files and seeds SQLite + ChromaDB on first startup.
Also loads seed_data.py for demo-ready state.
"""
from backend.db import sqlite_db, vector_db
from backend.seed_data import (
    SEED_CUSTOMERS, SEED_FEEDBACK_REQUESTS, SEED_LIFECYCLE_EVENTS,
    SEED_BUGS, SEED_CUSTOMER_ADOPTION, SEED_CUSTOMER_FEEDBACK,
    SEED_RELATED_REQUESTS, SEED_SLACK_NOTIFICATIONS
)


def is_already_ingested() -> bool:
    """Check if data has already been loaded."""
    return sqlite_db.get_request_count() > 0


def ingest_seed_data():
    """Load all seed data into SQLite and ChromaDB."""
    if is_already_ingested():
        print("[Ingester] Data already exists — skipping seed.")
        return

    print("[Ingester] Seeding database with demo data...")

    # 1. Customers
    for c in SEED_CUSTOMERS:
        sqlite_db.insert_customer(c)
    print(f"  ✓ {len(SEED_CUSTOMERS)} customers")

    # 2. Feedback Requests → SQLite + ChromaDB
    for fr in SEED_FEEDBACK_REQUESTS:
        sqlite_db.insert_feedback_request(fr)

        # Build embedding document: title + description + product area + accounts
        doc_parts = [fr["title"]]
        if fr.get("description"):
            doc_parts.append(fr["description"])
        if fr.get("product_area"):
            doc_parts.append(f"Product area: {fr['product_area']}")
        if fr.get("accounts_requesting"):
            doc_parts.append(f"Requested by: {fr['accounts_requesting']}")
        doc_text = " | ".join(doc_parts)

        vector_db.upsert_feature(
            request_id=fr["request_id"],
            text=doc_text,
            metadata={
                "type": fr["type"],
                "status": fr.get("status", "new"),
                "product_area": fr.get("product_area", ""),
                "priority": fr.get("priority", "medium"),
                "revenue_impact": fr.get("revenue_impact", ""),
            }
        )
    print(f"  ✓ {len(SEED_FEEDBACK_REQUESTS)} feedback requests (SQLite + ChromaDB)")

    # 3. Lifecycle Events
    for le in SEED_LIFECYCLE_EVENTS:
        sqlite_db.insert_lifecycle_event(le)
    print(f"  ✓ {len(SEED_LIFECYCLE_EVENTS)} lifecycle events")

    # 4. Bugs
    for b in SEED_BUGS:
        sqlite_db.insert_bug(b)
    print(f"  ✓ {len(SEED_BUGS)} bugs")

    # 5. Customer Adoption
    for ca in SEED_CUSTOMER_ADOPTION:
        sqlite_db.upsert_adoption(ca)
    print(f"  ✓ {len(SEED_CUSTOMER_ADOPTION)} adoption records")

    # 6. Customer Feedback
    for cf in SEED_CUSTOMER_FEEDBACK:
        sqlite_db.insert_customer_feedback(cf)
    print(f"  ✓ {len(SEED_CUSTOMER_FEEDBACK)} customer feedback entries")

    # 7. Related Requests
    for rr in SEED_RELATED_REQUESTS:
        sqlite_db.insert_related_request(rr)
    print(f"  ✓ {len(SEED_RELATED_REQUESTS)} related request links")

    # 8. Slack Notifications (audit log)
    for sn in SEED_SLACK_NOTIFICATIONS:
        sqlite_db.insert_slack_notification(sn)
    print(f"  ✓ {len(SEED_SLACK_NOTIFICATIONS)} slack notification records")

    print(f"[Ingester] Done. ChromaDB: {vector_db.get_count()} documents indexed.")
