from rest_framework import serializers
from .models import Account, Transaction
import re



class AccountSerializer(serializers.ModelSerializer):
    initial_deposit = serializers.DecimalField(max_digits=20, decimal_places=2, write_only=True)

    class Meta:
        model = Account
        fields = ['account_number', 'name', 'age', 'email', 'phone', 'balance','initial_deposit']
        read_only_fields=['account_number','balance']
        
    def validate_phone(self, value):
        if not re.match(r"^\d{10}$", value):
            raise serializers.ValidationError("Phone number is Invalid.")
        if Account.objects.filter(phone=value).exists():
            raise serializers.ValidationError("An account with this phone number already exists.")
        
        return value
    
    def validate_email(self, value):
        email = value.strip()
        if not email:
            raise serializers.ValidationError("Email can't be empty")
        if '..' in email or '--' in email or '.-' in email or '-.' in email:
            raise serializers.ValidationError("Invalid email.")
        if email.startswith(('.', '-')) or email.endswith(('.', '-')):
            raise serializers.ValidationError("Invalid email.")
        if ' ' in email:
            raise serializers.ValidationError("Invalid email.")
        if email.count('@') != 1:
            raise serializers.ValidationError("Invalid email.")
        return email
    
    def validate_name(self, value):
        name = ' '.join(value.strip().split())
        if not name:
            raise serializers.ValidationError("Name can't be empty")
        if name.isdigit():
            raise serializers.ValidationError("Name can't be a number")
        if '..' in name or name.startswith('.') or name.endswith('.'):
            raise serializers.ValidationError("Name is Invalid")
        if not all(char.isalpha() or char.isspace() or char == '.' for char in name):
            raise serializers.ValidationError("Name is Invalid")
        
        name = ' '.join(word.capitalize() for word in name.split())
        return name
    
    def validate_age(self, value):
        if not isinstance(value, int):
            raise serializers.ValidationError("Age must be an integer")
        if value <= 0 or value >= 100:
            raise serializers.ValidationError("Age is not Real")
        return value
        
    def create(self, validated_data):
        deposit = validated_data.pop('initial_deposit')
        account = Account.objects.create(**validated_data, balance=deposit)
        Transaction.objects.create(
            account=account,
            type="Initial deposit",
            amount=deposit,
            balance=deposit
        )
        return account


class TransactionSerializer(serializers.ModelSerializer):
    account_number = serializers.CharField(source='account.account_number', read_only=True)
    
    class Meta:
        model = Transaction
        fields = ['account_number', 'timestamp', 'type', 'amount', 'balance']
