from app.core.security import create_anonymous_token


class CrisisService:
    def create_session(self, message: str) -> dict:
        # Minimal stub that returns crisis session metadata
        token = create_anonymous_token()
        return {"session": token, "status": "connected", "message": message}


crisis_service = CrisisService()


