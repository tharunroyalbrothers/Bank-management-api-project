from rest_framework import generics, status
from rest_framework.response import Response
from .models import Account, Transaction
from .serializers import AccountSerializer, TransactionSerializer
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from django.shortcuts import get_object_or_404
from rest_framework.exceptions import NotFound
from decimal import Decimal
from rest_framework.permissions import IsAuthenticated
from login.authentication import CsrfExemptSessionAuthentication
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi


class TransactionListView(generics.ListAPIView):
    serializer_class = TransactionSerializer
    authentication_classes = [CsrfExemptSessionAuthentication]
    permission_classes = [IsAuthenticated] 

    def get_queryset(self):
        account_number = self.kwargs.get('account_number')
        try:
            account = Account.objects.get(account_number=account_number)
        except Account.DoesNotExist:
            raise NotFound(detail=f"Account with number {account_number} does not exist.")
        
        return Transaction.objects.filter(account=account).order_by('timestamp')


class CreateAccountView(generics.CreateAPIView):
    serializer_class = AccountSerializer
    authentication_classes = [CsrfExemptSessionAuthentication]
    permission_classes = [IsAuthenticated] 
    
    @swagger_auto_schema(
        operation_description="Create a new bank account (Admin must be logged in).",
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            required=["account_number", "account_type", "initial_balance"],
            properties={
                "account_number": openapi.Schema(type=openapi.TYPE_STRING, description="Unique account number"),
                "account_type": openapi.Schema(type=openapi.TYPE_STRING, description="Savings or Current"),
                "initial_balance": openapi.Schema(type=openapi.TYPE_NUMBER, description="Initial deposit amount"),
            },
        ),
        responses={
            201: "Account created successfully",
            403: "Please ask admin to login before creating the bank account",
        }
    )


    def post(self, request, *args, **kwargs):
        serializer = AccountSerializer(data=request.data)
        if serializer.is_valid():
            account = serializer.save(user=request.user)
            return Response(AccountSerializer(account).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def get(self, request, *args, **kwargs):
        return Response({"message": "Enter the details to create an account."}, status=status.HTTP_405_METHOD_NOT_ALLOWED)

class AccountDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Account.objects.all()
    serializer_class = AccountSerializer
    authentication_classes = [CsrfExemptSessionAuthentication]
    permission_classes = [IsAuthenticated] 
    lookup_field = 'account_number'

    def get_object(self):
        account_number = self.kwargs.get('account_number')
        try:
            return Account.objects.get(account_number=account_number)
        except Account.DoesNotExist:
            raise NotFound(detail=f"Account with number {account_number} does not exist.")

    def retrieve(self, request, *args, **kwargs):
        account = self.get_object()
        serializer = self.get_serializer(account)
        return Response(serializer.data)

    def update(self, request, *args, **kwargs):
        account = self.get_object()
        for field in ['name', 'age', 'email', 'phone']:
            if field in request.data:
                setattr(account, field, request.data[field])
        account.save()
        return Response(AccountSerializer(account).data)

    def destroy(self, request, *args, **kwargs):
        account = self.get_object()
        account.delete()
        return Response({'message': 'Account deleted successfully.'}, status=204)

class DepositView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = [CsrfExemptSessionAuthentication]
    permission_classes = [IsAuthenticated] 

    def get(self, request, account_number):
        try:
            account = Account.objects.get(account_number=account_number)
        except Account.DoesNotExist:
            raise NotFound(detail=f"Account with number {account_number} does not exist.")

        return Response({
            'message': 'Enter the amount to be deposited.',
            'account_details': {
                'account_number': account.account_number,
                'name': account.name,
                'phone': account.phone,
                'current_balance': account.balance
            }
        }, status=200)


    def post(self, request, account_number):
        amount = request.data.get('amount')
        if not amount:
            return Response({'message': 'Amount is required.'}, status=400)

        try:
            amount = Decimal(str(amount))
            if amount <= 0:
                raise ValueError
        except (ValueError,TypeError):
            return Response({'error': 'Invalid deposit amount.'}, status=400)

        try:
            account = Account.objects.get(account_number=account_number)
        except Account.DoesNotExist:
            return NotFound({'error': 'Account with this account number does not exist.'}, status=404)

        account.balance += amount
        account.save()

        Transaction.objects.create(
            account=account,
            type="Deposit",
            amount=amount,
            balance=account.balance
        )

        return Response({'message': 'Deposit successful.', 'balance': account.balance})
        

class WithdrawView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = [CsrfExemptSessionAuthentication]
    permission_classes = [IsAuthenticated] 
    
    def get(self, request, account_number):
        try:
            account = Account.objects.get(account_number=account_number)
        except Account.DoesNotExist:
            raise NotFound(detail=f"Account with number {account_number} does not exist.")

        return Response({
            'message': 'Enter the amount to be withdraw.',
            'account_details': {
                'account_number': account.account_number,
                'name': account.name,
                'phone': account.phone,
                'current_balance': account.balance
            }
        }, status=200)


    def post(self, request, account_number):
        amount = request.data.get('amount')
        if not amount:
            return Response({'message': 'Amount is required.'}, status=400)

        try:
            amount = Decimal(str(amount))
            if amount <= 0:
                raise ValueError
        except (ValueError,TypeError):
            return Response({'error': 'Invalid withdrawal amount.'}, status=400)

        try:
            account = Account.objects.get(account_number=account_number)
        except Account.DoesNotExist:
            return Response({'error': 'Account with this account number does not exist.'}, status=404)


        if account.balance < amount:
            return Response({'error': 'Insufficient balance.'}, status=400)

        account.balance -= amount
        account.save()

        Transaction.objects.create(
            account=account,
            type="Withdrawal",
            amount=amount,
            balance=account.balance
        )

        return Response({'message': 'Withdrawal successful.', 'balance': account.balance})