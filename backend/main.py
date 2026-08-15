"""
FeedbackOS — Flask Application Entry Point

From customer feedback to engineering delivery to customer adoption
— one connected lifecycle.

Startup:
1. Initialize SQLite database (create tables)
2. Initialize ChromaDB vector store
3. Ingest seed data (first run only)
4. Serve API + static frontend
"""
import os
from flask import Flask, send_from_directory, jsonify
from flask_cors import CORS

from backend.db.sqlite_db import init_db
from backend.db.vector_db import init_vector_db
from backend.services.data_ingester import ingest_seed_data
from backend.api.routes import blueprint

app = Flask(__name__)
CORS(app)

print("=" * 60)
print("  FeedbackOS — Starting up")
print("=" * 60)

# 1. Initialize SQLite
print("[Startup] Initializing SQLite database...")
init_db()

# 2. Initialize ChromaDB
print("[Startup] Initializing ChromaDB vector store...")
init_vector_db()

# 3. Ingest seed data (first run only)
print("[Startup] Checking data ingestion...")
ingest_seed_data()

print("=" * 60)
print("  FeedbackOS — Ready")
print("  Dashboard: http://localhost:8000")
print("=" * 60)

# API routes
app.register_blueprint(blueprint, url_prefix="/api")

# Static files (frontend)
frontend_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "frontend")

if os.path.exists(frontend_dir):
    @app.route("/static/<path:filename>")
    def serve_static(filename):
        return send_from_directory(frontend_dir, filename)

    @app.route("/")
    def serve_frontend():
        return send_from_directory(frontend_dir, "index.html")
else:
    @app.route("/")
    def root():
        return jsonify({"message": "FeedbackOS API is running. Frontend not found."})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
