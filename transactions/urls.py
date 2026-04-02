from django.urls import path
from .views import *

urlpatterns = [
    path('transactions/', TransactionListCreateView.as_view()),
    path('transactions/<int:pk>/', TransactionDetailView.as_view()),
    path('summary/', SummaryView.as_view()),
    path('viewer-transactions/', TransactionListView.as_view()),
    path('filter-transactions/', FilterTransactionView.as_view(), name='filter-transactions'),
    path('user-summary/', UserWiseSummaryView.as_view(), name='user-summary'),
]