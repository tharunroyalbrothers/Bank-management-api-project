from django.urls import path
from .views import CreateAccountView, AccountDetailView, TransactionListView,DepositView,WithdrawView

urlpatterns = [
    path('create/', CreateAccountView.as_view(), name='create-account'),
    path('view/<str:account_number>/', TransactionListView.as_view(), name='transactions-list'),
    path('update/<str:account_number>/',  AccountDetailView.as_view(), name='update-account'),
    path('delete/<str:account_number>/',  AccountDetailView.as_view(), name='delete-account'),
    path('deposit/<str:account_number>/', DepositView.as_view(), name='deposit'),
    path('withdraw/<str:account_number>/', WithdrawView.as_view(), name='withdraw'),
]
