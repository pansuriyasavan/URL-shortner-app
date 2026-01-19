from django.shortcuts import render, redirect, get_object_or_404
from .models import ShortURL, Click

def home(request):
    return render(request, "index.html")

def redirect_view(request, code):
    short = get_object_or_404(ShortURL, code=code)
    Click.objects.create(
        short_url=short,
        ip=request.META.get("REMOTE_ADDR"),
        ua=request.META.get("HTTP_USER_AGENT", "")
    )
    short.clicks += 1
    short.save()
    return redirect(short.target_url)
