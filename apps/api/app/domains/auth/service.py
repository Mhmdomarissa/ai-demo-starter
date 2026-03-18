class AuthService:
    def issue_token_placeholder(self, user_id: str) -> dict[str, str]:
        return {
            "user_id": user_id,
            "message": "Auth skeleton is ready. Add JWT/OAuth implementation for your project.",
        }
