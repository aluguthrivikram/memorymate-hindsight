"""
Hindsight integration boundary.

The project starts in safe DEMO MODE. Replace the marked methods with the
official Hindsight client/API used by your team before final submission.
Never commit API keys.
"""
import os

DEMO_MEMORIES = [
    {"type": "Preference", "text": "The user prefers concise explanations.", "source": "Demo", "relevance": 0.95},
    {"type": "Technology", "text": "The user prefers Python for AI and automation projects.", "source": "Demo", "relevance": 0.92},
    {"type": "Project", "text": "The user is working on an AI agent using persistent memory.", "source": "Demo", "relevance": 0.88},
]

class MemoryService:
    def __init__(self):
        self.demo_mode = os.getenv("HINDSIGHT_DEMO_MODE", "true").lower() == "true"
        self.bank_id = os.getenv("HINDSIGHT_BANK_ID", "memorymate")
        self.api_key = os.getenv("HINDSIGHT_API_KEY")
        self.local_retained = []

    def recall(self, query):
        if self.demo_mode:
            q = query.lower()
            candidates = DEMO_MEMORIES + self.local_retained
            matches = []
            for memory in candidates:
                words = [w for w in q.replace("?", "").split() if len(w) > 3]
                score = sum(1 for w in words if w in memory["text"].lower())
                if score:
                    item = dict(memory)
                    item["relevance"] = min(0.99, 0.70 + score * 0.07)
                    matches.append(item)
            return sorted(matches or DEMO_MEMORIES[:2],
                           key=lambda x: x["relevance"], reverse=True)[:5]

        # TODO: Replace with your actual Hindsight Recall call.
        # Example concept:
        # result = client.recall(bank_id=self.bank_id, query=query)
        return []

    def retain(self, user_message, assistant_response):
        if self.demo_mode:
            self.local_retained.append({
                "type": "Experience",
                "text": f"Recent interaction: {user_message}",
                "source": "Current session",
                "relevance": 0.80
            })
            return True

        # TODO: Replace with your actual Hindsight Retain call.
        return False

    def get_memories(self):
        return DEMO_MEMORIES + self.local_retained
