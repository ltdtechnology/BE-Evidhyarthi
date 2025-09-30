from rest_framework_simplejwt.authentication import JWTAuthentication

class LiveClassProxyUser:
    def __init__(self, user_id=None, username="", email="", role="", **kwargs):
        self.id = user_id
        self.username = username
        self.email = email
        self.role = role
        self.is_authenticated = True

class LiveClassJWTRemoteAuth(JWTAuthentication):
    def get_user(self, validated_token):
        return LiveClassProxyUser(
            user_id=validated_token.get("user_id"),
            username=validated_token.get("username", ""),
            email=validated_token.get("email", ""),
            role=validated_token.get("role", ""),
        )
