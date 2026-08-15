"""
FeedbackOS — Slack Incoming Webhook Service
Sends rich Block Kit notifications to developer Slack channel.

Per SOUL.md:
- Every notification includes: what was requested, AI analysis,
  why no existing match was found, and the closest near-miss.
"""
import json
import requests
from datetime import datetime
from backend.config import SLACK_WEBHOOK_URL


def _send_webhook(payload: dict) -> dict:
    """Send a payload to the Slack webhook URL."""
    if not SLACK_WEBHOOK_URL:
        print("[Slack] No webhook URL configured — skipping notification")
        return {"ok": False, "error": "no_webhook_url"}

    try:
        resp = requests.post(
            SLACK_WEBHOOK_URL,
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        if resp.status_code == 200:
            return {"ok": True, "response": resp.text}
        else:
            return {"ok": False, "error": f"HTTP {resp.status_code}: {resp.text}"}
    except Exception as e:
        print(f"[Slack Error] {e}")
        return {"ok": False, "error": str(e)}


def notify_new_feature_request(
    request_id: str,
    raw_text: str,
    triage_result: dict,
    ai_summary: str,
    closest_match: dict = None
) -> dict:
    """
    Send a rich Slack notification when a genuinely new feature request
    is created with no existing match in the vector store.
    """
    confidence_pct = int(triage_result.get("confidence", 0) * 100)
    priority = triage_result.get("priority", "medium").upper()
    product_area = triage_result.get("product_area", "other")
    team = triage_result.get("team", "product")
    title = triage_result.get("title", "Untitled Request")
    req_type = triage_result.get("type", "feature_request").replace("_", " ").title()

    # Build closest match text
    if closest_match:
        match_text = f"🔍 Closest existing: \"{closest_match.get('document', 'N/A')[:60]}\" ({int(closest_match.get('similarity', 0) * 100)}% similarity)"
    else:
        match_text = "🔍 No similar requests found in the database"

    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    blocks = [
        {
            "type": "header",
            "text": {"type": "plain_text", "text": f"🆕 New {req_type} — No Existing Match", "emoji": True}
        },
        {"type": "divider"},
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": f"*{request_id} — {title}*"
            }
        },
        {
            "type": "section",
            "fields": [
                {"type": "mrkdwn", "text": f"*Priority:*\n{priority}"},
                {"type": "mrkdwn", "text": f"*Confidence:*\n{confidence_pct}%"},
                {"type": "mrkdwn", "text": f"*Product Area:*\n{product_area}"},
                {"type": "mrkdwn", "text": f"*Routed To:*\n{team}"},
            ]
        },
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": f"📝 *Customer Input:*\n>\"{raw_text[:300]}{'...' if len(raw_text) > 300 else ''}\""
            }
        },
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": f"🤖 *AI Summary:*\n{ai_summary}"
            }
        },
        {
            "type": "context",
            "elements": [
                {"type": "mrkdwn", "text": match_text},
                {"type": "mrkdwn", "text": f"⏰ {now}"}
            ]
        },
        {"type": "divider"},
    ]

    payload = {"blocks": blocks}
    return _send_webhook(payload)


def notify_blocking_bug(request_id: str, bug_id: str, bug_title: str, severity: str, request_title: str) -> dict:
    """Send a notification when a critical blocking bug is attached."""
    blocks = [
        {
            "type": "header",
            "text": {"type": "plain_text", "text": "🚨 Blocking Bug Detected", "emoji": True}
        },
        {"type": "divider"},
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": f"*{bug_id}* is blocking *{request_id}* ({request_title})"
            }
        },
        {
            "type": "section",
            "fields": [
                {"type": "mrkdwn", "text": f"*Bug:*\n{bug_title}"},
                {"type": "mrkdwn", "text": f"*Severity:*\n{severity.upper()}"},
            ]
        },
        {"type": "divider"},
    ]

    payload = {"blocks": blocks}
    return _send_webhook(payload)
