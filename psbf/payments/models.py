from django.db import models
import uuid

# Create your models here.
class Payment(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    external_transaction_id = models.CharField(max_length=100, unique=True)
    paymendent_method = models.CharField(max_length=50)
    payment_status = models.CharField(max_length=20)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    payment_url = models.URLField(blank=True, null=True)
    paid_at = models.DateTimeField(blank=True, null=True)
    