from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import ShortURL
from .utils import generate_code

class ShortenURLAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        short = ShortURL.objects.create(
            brand=request.brand,
            customer=request.customer,
            target_url=request.data["url"],
            code=generate_code()
        )
        return Response({
            "short_url": f"https://{request.get_host()}/{short.code}"
        })
