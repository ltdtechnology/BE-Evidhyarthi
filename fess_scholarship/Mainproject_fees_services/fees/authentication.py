# fees/authentication.py or scholarship/authentication.py

from rest_framework_simplejwt.authentication import JWTAuthentication

class JWTProxyUser:
    def __init__(self, user_id=None, username="", email="", role="", **kwargs):
        self.id = user_id
        self.username = username
        self.email = email
        self.role = role  # The important bit for permissions!
        self.is_authenticated = True

    def __str__(self):
        return f"{self.username} ({self.role})"

class JWTRemoteAuth(JWTAuthentication):
    """
    Custom JWT authentication that creates a proxy user object
    with the fields required for permission checks (e.g., role).
    """
    def get_user(self, validated_token):
        # Adapt keys as per your JWT payload keys!
        return JWTProxyUser(
            user_id=validated_token.get("user_id"),
            username=validated_token.get("username", ""),  # if your JWT has it
            email=validated_token.get("email", ""),
            role=validated_token.get("role", ""),
        )
