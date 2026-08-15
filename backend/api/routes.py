"""
FeedbackOS — API Routes (Flask Implementation)
"""
from flask import Blueprint, request, jsonify
from datetime import datetime

from backend.config import SIMILARITY_THRESHOLD
from backend.db import sqlite_db, vector_db
from backend.services import kimi_service, slack_service

blueprint = Blueprint('api', __name__)

@blueprint.route("/health", methods=["GET"])
def health_check():
    return jsonify({
        "status": "ok",
        "service": "FeedbackOS",
        "vector_db_count": vector_db.get_count(),
        "sqlite_count": sqlite_db.get_request_count(),
    })

@blueprint.route("/dashboard", methods=["GET"])
def get_dashboard():
    return jsonify(sqlite_db.get_dashboard_stats())

@blueprint.route("/customers", methods=["GET"])
def list_customers():
    return jsonify(sqlite_db.get_all_customers())

@blueprint.route("/intake", methods=["POST"])
def intake_feedback():
    req = request.json or {}
    raw_text = req.get("raw_text", "").strip()
    if not raw_text:
        return jsonify({"error": "raw_text cannot be empty"}), 400

    triage = kimi_service.triage_feedback(raw_text)
    search_query = f"{triage.get('title', '')} {triage.get('summary', '')}"
    matches = vector_db.search_similar(search_query, n_results=5)
    
    best_match = matches[0] if matches else None
    best_similarity = best_match["similarity"] if best_match else 0
    
    if best_match and best_similarity >= SIMILARITY_THRESHOLD:
        matched_request = sqlite_db.get_request_by_id(best_match["request_id"])
        if matched_request:
            confirmation = kimi_service.check_similarity_reasoning(raw_text, matched_request)
            if confirmation.get("is_match", True):
                return jsonify({
                    "status": "matched",
                    "query": raw_text,
                    "triage": triage,
                    "match": {**matched_request, "similarity_score": best_similarity},
                    "ai_explanation": confirmation.get("explanation", ""),
                    "similar_features": matches[:3]
                })

    request_id = sqlite_db.get_next_request_id()
    new_request = {
        "request_id": request_id,
        "customer_id": req.get("customer_id"),
        "title": triage.get("title", raw_text[:60]),
        "description": triage.get("summary", raw_text[:200]),
        "raw_input": raw_text,
        "type": triage.get("type", "feature_request"),
        "priority": triage.get("priority", "medium"),
        "owner_team": triage.get("team", "product"),
        "status": "new",
        "product_area": triage.get("product_area", "other"),
        "ai_confidence": triage.get("confidence", 0.5),
        "ai_reasoning": triage.get("reason", ""),
        "source": req.get("source", "direct"),
    }
    sqlite_db.insert_feedback_request(new_request)
    sqlite_db.insert_lifecycle_event({
        "request_id": request_id, "stage": "new", "action": "created",
        "actor": "AI Triage", "notes": "AI classified and routed."
    })
    
    doc_text = f"{new_request['title']} | {new_request['description']}"
    vector_db.upsert_feature(request_id, doc_text, {"type": new_request["type"], "status": "new"})
    
    ai_summary = kimi_service.generate_slack_summary(raw_text, triage)
    slack_result = slack_service.notify_new_feature_request(request_id, raw_text, triage, ai_summary, best_match)
    
    return jsonify({
        "status": "new_request",
        "query": raw_text,
        "triage": triage,
        "request": new_request,
        "slack_notification": {"sent": slack_result.get("ok", False), "summary": ai_summary},
        "similar_features": matches[:3] if matches else []
    })

@blueprint.route("/search", methods=["POST"])
def search_feature():
    req = request.json or {}
    query = req.get("query", "").strip()
    if not query:
        return jsonify({"error": "query cannot be empty"}), 400

    matches = vector_db.search_similar(query, n_results=5)
    best_match = matches[0] if matches else None
    if best_match and best_match["similarity"] >= SIMILARITY_THRESHOLD:
        matched_request = sqlite_db.get_request_by_id(best_match["request_id"])
        if matched_request:
            return jsonify({
                "status": "found", "query": query,
                "match": {**matched_request, "similarity_score": best_match["similarity"]},
                "similar_features": matches[:3]
            })

    return jsonify({"status": "not_found", "query": query, "closest_matches": matches[:3] if matches else []})

@blueprint.route("/requests", methods=["GET"])
def list_requests():
    return jsonify(sqlite_db.get_all_requests(
        status=request.args.get("status"),
        req_type=request.args.get("type"),
        team=request.args.get("team"),
        product_area=request.args.get("product_area")
    ))

@blueprint.route("/requests/<request_id>", methods=["GET"])
def get_request_detail(request_id):
    detail = sqlite_db.get_request_detail(request_id)
    if not detail:
        return jsonify({"error": "not found"}), 404
    return jsonify(detail)

@blueprint.route("/requests/<request_id>/advance", methods=["PATCH"])
def advance_request(request_id):
    req = request.json or {}
    actor = req.get("actor", "System")
    req_data = sqlite_db.get_request_by_id(request_id)
    if not req_data:
        return jsonify({"error": "not found"}), 404
        
    stages = sqlite_db.LIFECYCLE_STAGES
    current = req_data["status"]
    idx = stages.index(current)
    if idx >= len(stages) - 1:
        return jsonify({"error": "already final"}), 400
    
    next_stage = stages[idx + 1]
    sqlite_db.update_request_status(request_id, next_stage, actor)
    
    if next_stage == "shipped":
        sqlite_db.upsert_adoption({"request_id": request_id, "feature_shipped": True, "shipped_at": datetime.now().isoformat()})
        
    return jsonify({"request_id": request_id, "previous_stage": current, "new_stage": next_stage, "actor": actor})

@blueprint.route("/requests/<request_id>/bugs", methods=["POST"])
def create_bug(request_id):
    req = request.json or {}
    req_data = sqlite_db.get_request_by_id(request_id)
    bug_id = sqlite_db.get_next_bug_id()
    bug_data = {
        "bug_id": bug_id, "request_id": request_id,
        "title": req.get("title"), "severity": req.get("severity", "medium"),
        "assigned_to": req.get("assigned_to"), "is_blocking": req.get("is_blocking", False)
    }
    sqlite_db.insert_bug(bug_data)
    if bug_data["is_blocking"]:
        slack_service.notify_blocking_bug(request_id, bug_id, bug_data["title"], bug_data["severity"], req_data["title"])
    return jsonify({"bug_id": bug_id, **bug_data})

@blueprint.route("/bugs/<bug_id>", methods=["PATCH"])
def update_bug(bug_id):
    req = request.json or {}
    sqlite_db.update_bug_status(bug_id, req.get("status"))
    return jsonify({"bug_id": bug_id, "status": req.get("status")})

@blueprint.route("/requests/<request_id>/adoption", methods=["PATCH"])
def update_adoption(request_id):
    req = request.json or {}
    data = {"request_id": request_id}
    now = datetime.now().isoformat()
    if req.get("feature_shipped") is not None:
        data["feature_shipped"] = req.get("feature_shipped")
        if data["feature_shipped"]: data["shipped_at"] = now
    if req.get("demo_given") is not None:
        data["demo_given"] = req.get("demo_given")
        if data["demo_given"]: data["demo_at"] = now
    if req.get("customer_tried") is not None:
        data["customer_tried"] = req.get("customer_tried")
        if data["customer_tried"]: data["tried_at"] = now
    if req.get("feedback_received") is not None:
        data["feedback_received"] = req.get("feedback_received")
        if data["feedback_received"]: data["feedback_at"] = now
    sqlite_db.upsert_adoption(data)
    return jsonify({"request_id": request_id, "adoption_updated": data})

@blueprint.route("/requests/<request_id>/feedback", methods=["POST"])
def submit_feedback(request_id):
    req = request.json or {}
    req_data = sqlite_db.get_request_by_id(request_id)
    analysis = kimi_service.analyze_post_shipment_feedback(req_data, req.get("feedback_text"))
    feedback_data = {
        "request_id": request_id, "feedback_text": req.get("feedback_text"),
        "sentiment": analysis.get("sentiment", "neutral"),
        "is_new_request": analysis.get("is_new_request", False)
    }
    linked_request_id = None
    if analysis.get("is_new_request"):
        linked_request_id = sqlite_db.get_next_request_id()
        new_req = {
            "request_id": linked_request_id, "customer_id": req_data.get("customer_id"),
            "title": analysis.get("title", ""), "description": analysis.get("summary", ""),
            "raw_input": req.get("feedback_text"), "type": analysis.get("type", "feature_request"),
            "status": "new", "owner_team": "product", "priority": "high"
        }
        sqlite_db.insert_feedback_request(new_req)
        sqlite_db.insert_related_request({"source_request_id": request_id, "linked_request_id": linked_request_id, "relationship": "spawned_from"})
        feedback_data["linked_request_id"] = linked_request_id
        
    sqlite_db.upsert_adoption({"request_id": request_id, "feedback_received": True, "feedback_at": datetime.now().isoformat()})
    sqlite_db.insert_customer_feedback(feedback_data)
    return jsonify({"request_id": request_id, "analysis": analysis, "new_request_created": linked_request_id})

@blueprint.route("/requests/<request_id>/summary", methods=["GET"])
def get_ai_summary(request_id):
    detail = sqlite_db.get_request_detail(request_id)
    summary = kimi_service.summarize_lifecycle(detail["request"], detail["lifecycle_events"], detail["bugs"])
    return jsonify({"request_id": request_id, "summary": summary})
