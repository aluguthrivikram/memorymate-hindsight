import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from services.memory_service import MemoryService
from services.llm_service import LLMService

load_dotenv()
app = Flask(__name__)
memory_service = MemoryService()
llm_service = LLMService()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/memory")
def memory_dashboard():
    return render_template("memory.html", memories=memory_service.get_memories())

@app.route("/recall")
def recall_page():
    return render_template("recall.html")

@app.route("/comparison")
def comparison():
    return render_template("comparison.html")

@app.post("/api/chat")
def chat():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    if not message:
        return jsonify({"error": "Message is required."}), 400

    memories = memory_service.recall(message)
    response = llm_service.generate(message, memories)
    memory_service.retain(message, response)

    return jsonify({"response": response, "memories": memories, "retained": True})

@app.post("/api/recall")
def recall():
    data = request.get_json(silent=True) or {}
    query = (data.get("query") or "").strip()
    if not query:
        return jsonify({"error": "Query is required."}), 400
    return jsonify({"query": query, "results": memory_service.recall(query)})

if __name__ == "__main__":
    app.run(debug=True)
