from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from core.models import Brand

class BrandAPIKeyAuthentication(BaseAuthentication):
    def authenticate(self, request):
        auth = request.headers.get("Authorization")
        if not auth or not auth.startswith("Bearer "):
            return None
        key = auth.split(" ")[1]
        try:
            brand = Brand.objects.get(api_key=key)
        except Brand.DoesNotExist:
            raise AuthenticationFailed("Invalid API Key")
        request.brand = brand
        return (brand, None)
