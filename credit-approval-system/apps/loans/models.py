from django.db import models
from apps.customers.models import Customer


class Loan(models.Model):

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name="loans"
    )

    loan_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    interest_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2
    )

    tenure = models.PositiveIntegerField(
        help_text="Tenure in months"
    )

    monthly_installment = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    emis_paid_on_time = models.PositiveIntegerField(default=0)

    start_date = models.DateField()
    end_date = models.DateField()

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=["customer"]),
            models.Index(fields=["is_active"]),
        ]

    def __str__(self):
        return f"Loan {self.id} - Customer {self.customer_id}"