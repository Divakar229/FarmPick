from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator

# Create your models here.


class Farm(models.Model):

    class Status(models.TextChoices):
        PENDING='pending','Pending'
        VERIFIED='verified','Verified'
        REJECTED='rejected','Rejected'

    owner=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='farms')
    name=models.CharField(max_length=150)
    district=models.CharField(max_length=100)
    address=models.TextField()
    timings=models.CharField(max_length=100,blank=True)
    entry_fee = models.DecimalField(max_digits=8, decimal_places=2, default=0,validators=[MinValueValidator(0)])
    phone=models.CharField(max_length=10,blank=True)
    description=models.TextField(blank=True)

    organic_claim = models.BooleanField(default=False)
    certificate_number = models.CharField(max_length=100, blank=True)
    verification_status=models.CharField(max_length=10,choices=Status.choices,default=Status.PENDING)
    rejection_reason=models.TextField(blank=True)
    created_at=models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.name





from decimal import Decimal
class PickPost(models.Model):
    class Status(models.TextChoices):
        OPEN = 'open', 'Open'
        SOLD_OUT = 'sold_out', 'Sold Out'
        UNAVAILABLE = 'unavailable', 'Unavailable'
        
    farm=models.ForeignKey(Farm,on_delete=models.CASCADE,related_name='posts')
    crop_name = models.CharField(max_length=100)
    price_per_kg = models.DecimalField(max_digits=8, decimal_places=2,
                                       validators=[MinValueValidator(Decimal('0.01'))])
    total_kg = models.DecimalField(max_digits=8, decimal_places=2,
                                   validators=[MinValueValidator(Decimal('0.01'))])
    kg_left = models.DecimalField(max_digits=8, decimal_places=2,
                                  validators=[MinValueValidator(0)])
    available_from = models.DateField()
    available_until = models.DateField()
    status = models.CharField(max_length=12, choices=Status.choices, default=Status.OPEN)
    note = models.CharField(max_length=255, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.crop_name} at {self.farm}'

    # optional extra: keep status in step with the quantity
    def save(self, *args, **kwargs):
        if self.kg_left == 0 and self.status == self.Status.OPEN:
            self.status = self.Status.SOLD_OUT
        elif self.kg_left > 0 and self.status == self.Status.SOLD_OUT:
            self.status = self.Status.OPEN
        super().save(*args, **kwargs)
