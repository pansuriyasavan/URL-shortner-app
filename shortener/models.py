from django.db import models
from core.models import Brand, Customer

class ShortURL(models.Model):
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    customer = models.ForeignKey(Customer, null=True, blank=True, on_delete=models.CASCADE)
    code = models.CharField(max_length=10)
    target_url = models.URLField()
    clicks = models.PositiveIntegerField(default=0)

    class Meta:
        unique_together = ("brand", "code")

class Click(models.Model):
    short_url = models.ForeignKey(ShortURL, on_delete=models.CASCADE)
    ip = models.GenericIPAddressField()
    ua = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
