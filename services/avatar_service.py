import os
from typing import Dict, Optional


class AvatarServiceError(RuntimeError):
    pass


class AvatarService:
    """Embeds a Beyond Presence managed agent directly via its share URL."""

    def __init__(self):
        self.agent_id = os.getenv("BEYOND_PRESENCE_AGENT_ID", "").strip()

    def create_session(self, name: str, role: str, resume_summary: str) -> Dict:
        if not self.agent_id:
            raise AvatarServiceError(
                "BEYOND_PRESENCE_AGENT_ID is missing. Add it to the .env file."
            )

        embed_url = f"https://bey.chat/{self.agent_id}"
        return {
            "agent_id": self.agent_id,
            "candidate_name": name,
            "target_role": role,
            "embed_url": embed_url,
        }

    @staticmethod
    def find_embed_url(session: Dict) -> Optional[str]:
        value = session.get("embed_url")
        if isinstance(value, str) and value.startswith(("http://", "https://")):
            return value
        return None