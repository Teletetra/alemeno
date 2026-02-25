from django.db import models


class Customer(models.Model):

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    age = models.PositiveIntegerField()

    phone_number = models.CharField(max_length=15, unique=True)

    monthly_income = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    approved_limit = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    current_debt = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=["phone_number"]),
        ]

    def __str__(self):
        return f"{self.first_name} {self.last_name}"