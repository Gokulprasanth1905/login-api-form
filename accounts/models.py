from django.db import models

class User(models.Model):
    first_name = models.CharField(max_length=50)
    last_name  = models.CharField(max_length=50)
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=200)
    email = models.EmailField(blank=True, null=True)
    place = models.CharField(max_length=50, blank=True, null=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username

class PlaceDetail(models.Model):
    place = models.CharField(max_length=150)
    package_days = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=12, decimal_places=2)  # total package price
    per_person = models.PositiveIntegerField()
    incharge_name = models.CharField(max_length=100, blank=True, null=True)
    incharge_contact = models.CharField(max_length=30, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Place Detail"
        verbose_name_plural = "Place Details"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.place} ({self.package_days} days)"