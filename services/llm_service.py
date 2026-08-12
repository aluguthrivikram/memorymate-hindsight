"""LLM integration boundary. Default mode is safe demo mode."""
import os

class LLMService:
    def __init__(self):
        self.demo_mode = os.getenv("LLM_DEMO_MODE", "true").lower() == "true"

    def generate(self, message, memories):
        if self.demo_mode:
            if memories:
                return (
                    f'Using recalled memory — "{memories[0]["text"]}" — '
                    f'I can personalize the answer to: "{message}". '
                    "In production, this recalled context would be passed to your LLM."
                )
            return f'I received: "{message}". No specific long-term memory was required.'
        # TODO: Add your actual LLM provider here.
        return "LLM integration is not configured."
