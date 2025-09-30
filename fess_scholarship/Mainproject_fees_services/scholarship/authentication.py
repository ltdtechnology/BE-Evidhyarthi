# scholarship/authentication.py

from rest_framework_simplejwt.authentication import JWTAuthentication

class ScholarshipProxyUser:
    """
    Mimics a Django user object for authentication based on JWT payload.
    """
    def __init__(self, user_id=None, username="", email="", role="", **kwargs):
        self.id = user_id
        self.username = username
        self.email = email
        self.role = role
        self.is_authenticated = True

    def __str__(self):
        return f"{self.username} ({self.role})"

class ScholarshipJWTRemoteAuth(JWTAuthentication):
    """
    Custom authentication class that returns a proxy user built from JWT claims.
    """
    def get_user(self, validated_token):
        return ScholarshipProxyUser(
            user_id=validated_token.get("user_id"),
            username=validated_token.get("username", ""),
            email=validated_token.get("email", ""),
            role=validated_token.get("role", ""),
        )
