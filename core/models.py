import uuid
from django.db import models
from django.contrib.auth.models import User

class Brand(models.Model):
    name = models.CharField(max_length=100)
    domain = models.CharField(max_length=255, unique=True)
    app_name = models.CharField(max_length=100)
    primary_color = models.CharField(max_length=20)
    logo_url = models.URLField(blank=True)
    api_key = models.UUIDField(default=uuid.uuid4, unique=True)
    rate_limit_per_minute = models.PositiveIntegerField(default=60)
    
    def __str__(self):
        return f"{self.name} ({self.domain})"

class Domain(models.Model):
    brand = models.ForeignKey(
        Brand,
        on_delete=models.CASCADE,
        related_name="domains"
    )
    hostname = models.CharField(max_length=255, unique=True)
    verified = models.BooleanField(default=False)
    
    def __str__(self):
        status = "✓" if self.verified else "✗"
        return f"{self.hostname} [{status}]"


class Customer(models.Model):
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.name} ({self.brand.name})"

class CustomerDomain(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    hostname = models.CharField(max_length=255, unique=True)
    verified = models.BooleanField(default=False)
    
    def __str__(self):
        status = "✓" if self.verified else "✗"
        return f"{self.hostname} → {self.customer.name} [{status}]"

class BrandUser(models.Model):
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.user.username} @ {self.brand.name}"
