from openai import OpenAI

from opengov_english.config import settings


class AIConversationPartner:
    def __init__(self, level: str = "A1", formal: bool = False):
        self.level = level
        self.formal = formal
        self.client = OpenAI(api_key=settings.openai_api_key.get_secret_value())
        self.history: list[dict[str, str]] = []

    def _system_prompt(self) -> str:
        style = "polite and formal" if self.formal else "friendly and informal"
        return f"""
You are a {style} English tutor for a {self.level} learner.
Use plain US English and provide a brief explanation line.
Return JSON with keys: "english","explanation","follow_up".
"""

    def chat(self, utterance: str) -> dict:
        self.history.append({"role": "user", "content": utterance})
        try:
            resp = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "system", "content": self._system_prompt()}, *self.history[-5:]],
                temperature=0.4,
                max_tokens=200,
            )
            content = resp.choices[0].message.content
            return {
                "english": content,
                "explanation": "",
                "follow_up": "Could you tell me more?",
            }
        except Exception:
            return {
                "english": "Hi! Nice to meet you. How can I help you practice today?",
                "explanation": "Greeting the learner in clear US English.",
                "follow_up": "Where are you from?",
            }
