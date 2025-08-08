from django.db import models
from django.db.models.functions import Cast
from django.db.models import IntegerField
from django.contrib.auth.models import User


class Account(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    account_number = models.CharField(max_length=12, unique=True, primary_key=True)
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    email = models.EmailField()
    phone = models.CharField(max_length=10,unique=True)
    balance = models.DecimalField(max_digits=20, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.account_number:
            last_account = Account.objects.annotate(
                number_as_int=Cast('account_number', IntegerField())
            ).order_by('-number_as_int').first()
            
            last_number = int(last_account.account_number) if last_account else 0
            self.account_number = str(last_number + 1).zfill(12)
        super().save(*args, **kwargs)
    def __str__(self):
        return f"{self.account_number} - {self.name}"

class Transaction(models.Model):
    account = models.ForeignKey(Account, on_delete=models.CASCADE, related_name='transactions')
    timestamp = models.DateTimeField(auto_now_add=True)
    type = models.CharField(max_length=50)  
    amount = models.DecimalField(max_digits=20, decimal_places=2)
    balance = models.DecimalField(max_digits=20, decimal_places=2)

    def __str__(self):
        return f"{self.account.account_number} - {self.type} - ₹{self.amount} on {self.timestamp.strftime('%Y-%m-%d %H:%M')}"

