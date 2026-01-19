from django.urls import path
from .views import home, redirect_view
from .api_views import ShortenURLAPIView

urlpatterns = [
    path("", home),
    path("api/shorten/", ShortenURLAPIView.as_view()),
    path("<str:code>/", redirect_view),
]
