"""
FeedbackOS — Kimi K2.6 LLM Service (Moonshot API)
OpenAI-compatible API for AI triage, feedback analysis, and summarization.

Per SOUL.md:
- AI classifies, extracts, reasons, and recommends
- AI does NOT control application state
- Every output includes confidence score and reasoning
"""
import json
import traceback
from openai import OpenAI
from backend.config import KIMI_API_KEY, KIMI_BASE_URL, KIMI_MODEL

_client = None


def get_client():
    global _client
    if _client is None:
        _client = OpenAI(
            api_key=KIMI_API_KEY,
            base_url=KIMI_BASE_URL
        )
    return _client


def _call_kimi(system_prompt: str, user_prompt: str, expect_json: bool = True):
    """Make a call to Kimi K2.6 and return parsed response."""
    if not KIMI_API_KEY:
        # Fallback when no API key is configured
        return None

    try:
        client = get_client()
        kwargs = {
            "model": KIMI_MODEL,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            "temperature": 0.3,
        }
        if expect_json:
            kwargs["response_format"] = {"type": "json_object"}

        response = client.chat.completions.create(**kwargs)
        content = response.choices[0].message.content

        if expect_json:
            return json.loads(content)
        return content
    except Exception as e:
        print(f"[Kimi API Error] {e}")
        traceback.print_exc()
        return None


# ─── SOUL.md: Triage Raw Feedback ─────────────────────────

TRIAGE_SYSTEM_PROMPT = """You are FeedbackOS, a Product Feedback Lifecycle Intelligence system for a drone fleet management platform (FlytBase).

Your job is to classify raw customer feedback into a structured request.

You must return valid JSON with these exact fields:
{
  "type": "feature_request" | "bug" | "support",
  "title": "Short descriptive title (max 10 words)",
  "summary": "One-sentence summary of what the customer needs",
  "team": "product" | "engineering" | "support",
  "priority": "critical" | "high" | "medium" | "low",
  "product_area": "missions" | "fleet" | "dashboard" | "reports" | "streaming" | "integrations" | "other",
  "confidence": 0.0 to 1.0,
  "reason": "One sentence explaining your classification"
}

Rules:
- Feature Request → something new that doesn't exist yet → route to product
- Bug → something existing that is broken → route to engineering
- Support → help with existing functionality → route to support
- Be precise, not verbose. State facts clearly.
- Always provide a confidence score and reasoning.
- If confidence is below 0.70, note that human review is recommended."""


def triage_feedback(raw_text: str) -> dict:
    """
    Classify raw customer input into a structured feedback request.
    Returns: {type, title, summary, team, priority, product_area, confidence, reason}
    """
    result = _call_kimi(TRIAGE_SYSTEM_PROMPT, f"Customer feedback:\n\n\"{raw_text}\"")

    if result is None:
        # Fallback: basic classification without AI
        return {
            "type": "feature_request",
            "title": raw_text[:60].strip(),
            "summary": raw_text[:200].strip(),
            "team": "product",
            "priority": "medium",
            "product_area": "other",
            "confidence": 0.50,
            "reason": "AI unavailable — classified with default rules. Human review recommended."
        }
    return result


# ─── SOUL.md: Duplicate/Similarity Confirmation ───────────

SIMILARITY_SYSTEM_PROMPT = """You are FeedbackOS. A customer made a request, and a semantic search found a potentially similar existing feature request in the database.

Analyze whether the customer's request is truly the same as the existing feature.

Return valid JSON:
{
  "is_match": true | false,
  "explanation": "Why this is or isn't a match (2-3 sentences max)",
  "confidence": 0.0 to 1.0
}

Rules:
- A match means the customer's core need would be fully or substantially satisfied by the existing feature
- Minor wording differences don't matter — focus on functional intent
- If the customer's request adds significant new requirements beyond the existing feature, it's NOT a match"""


def check_similarity_reasoning(query: str, matched_feature: dict) -> dict:
    """
    Ask Kimi to confirm whether a ChromaDB match is truly relevant.
    Returns: {is_match, explanation, confidence}
    """
    prompt = f"""Customer request:
\"{query}\"

Existing feature found in database:
- Title: {matched_feature.get('title', '')}
- Description: {matched_feature.get('description', '')}
- Status: {matched_feature.get('status', '')}
- Product Area: {matched_feature.get('product_area', '')}
- Accounts Requesting: {matched_feature.get('accounts_requesting', '')}"""

    result = _call_kimi(SIMILARITY_SYSTEM_PROMPT, prompt)
    if result is None:
        return {"is_match": True, "explanation": "AI unavailable — match assumed based on vector similarity.", "confidence": 0.5}
    return result


# ─── SOUL.md: Post-Shipment Feedback Analysis ─────────────

FEEDBACK_ANALYSIS_SYSTEM_PROMPT = """You are FeedbackOS. A customer is providing feedback on a feature that was shipped to them.

Determine whether this feedback is:
1. Normal feedback (satisfaction, minor suggestion, clarification within the existing feature's scope)
2. Actually a new feature request (functionality NOT covered by the shipped feature)

Return valid JSON:
{
  "is_new_request": true | false,
  "type": "feature_request" | "bug" | "support",
  "title": "Title for the new request (only if is_new_request is true, else empty string)",
  "summary": "Brief summary of the feedback",
  "sentiment": "positive" | "neutral" | "negative",
  "confidence": 0.0 to 1.0,
  "reason": "Why you believe this is or isn't a new request (2-3 sentences)"
}

Rules:
- If the customer mentions something the shipped feature already handles, it's normal feedback
- If the customer is asking for functionality beyond what was shipped, it IS a new request
- Always provide confidence and reasoning"""


def analyze_post_shipment_feedback(original_request: dict, feedback_text: str) -> dict:
    """
    Analyze post-shipment customer feedback to detect new requirements.
    Returns: {is_new_request, type, title, summary, sentiment, confidence, reason}
    """
    prompt = f"""Original shipped feature:
- Title: {original_request.get('title', '')}
- Description: {original_request.get('description', '')}
- Product Area: {original_request.get('product_area', '')}

Customer feedback after trying the feature:
\"{feedback_text}\""""

    result = _call_kimi(FEEDBACK_ANALYSIS_SYSTEM_PROMPT, prompt)
    if result is None:
        return {
            "is_new_request": False,
            "type": "feature_request",
            "title": "",
            "summary": feedback_text[:200],
            "sentiment": "neutral",
            "confidence": 0.50,
            "reason": "AI unavailable — defaulting to normal feedback. Human review recommended."
        }
    return result


# ─── SOUL.md: Status Summarization ────────────────────────

SUMMARY_SYSTEM_PROMPT = """You are FeedbackOS. Generate a concise lifecycle status summary for a feedback request.

The summary should answer: "What happened to this request?"

Write 2-4 sentences maximum. Include: current stage, key dates, blockers (if any), and next expected step.
Be precise and professional. Do not use emoji or casual language.
Return the summary as plain text, not JSON."""


def summarize_lifecycle(request: dict, events: list, bugs: list) -> str:
    """
    Generate a human-readable lifecycle status summary.
    Returns: plain text summary string.
    """
    events_text = "\n".join([
        f"- {e.get('started_at', '')}: {e.get('stage', '')} — {e.get('action', '')} ({e.get('actor', '')}): {e.get('notes', '')}"
        for e in events
    ])

    bugs_text = "\n".join([
        f"- {b.get('bug_id', '')}: {b.get('title', '')} (severity: {b.get('severity', '')}, status: {b.get('status', '')}, blocking: {b.get('is_blocking', False)})"
        for b in bugs
    ]) if bugs else "None"

    prompt = f"""Request:
- ID: {request.get('request_id', '')}
- Title: {request.get('title', '')}
- Type: {request.get('type', '')}
- Status: {request.get('status', '')}
- Priority: {request.get('priority', '')}
- Owner: {request.get('owner_team', '')}

Lifecycle Events:
{events_text}

Attached Bugs:
{bugs_text}"""

    result = _call_kimi(SUMMARY_SYSTEM_PROMPT, prompt, expect_json=False)
    if result is None:
        return f"{request.get('request_id', 'Unknown')} is currently in {request.get('status', 'unknown')} stage. AI summary unavailable."
    return result


# ─── Slack Summary Generation ─────────────────────────────

SLACK_SUMMARY_SYSTEM_PROMPT = """You are FeedbackOS. Generate a brief summary of a new feature request for a Slack notification.

Write 2-3 sentences max. Include: what the customer wants, why it matters, and the recommended product area.
Be precise and professional."""


def generate_slack_summary(raw_text: str, triage_result: dict) -> str:
    """Generate a concise summary for Slack notification."""
    prompt = f"""Raw customer input: \"{raw_text}\"

AI Triage Result:
- Type: {triage_result.get('type', '')}
- Title: {triage_result.get('title', '')}
- Team: {triage_result.get('team', '')}
- Priority: {triage_result.get('priority', '')}
- Product Area: {triage_result.get('product_area', '')}
- Confidence: {triage_result.get('confidence', '')}"""

    result = _call_kimi(SLACK_SUMMARY_SYSTEM_PROMPT, prompt, expect_json=False)
    if result is None:
        return f"New {triage_result.get('type', 'request')}: {triage_result.get('title', raw_text[:60])}. Priority: {triage_result.get('priority', 'medium')}."
    return result
