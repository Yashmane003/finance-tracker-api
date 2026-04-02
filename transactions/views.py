from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from transactions.permission import IsAdmin, IsAdminOrAnalystOrViewer, IsAnalyst, IsViewer
from .models import Transaction
from .serializers import RegisterSerializer, TransactionSerializer
from django.db.models import Sum
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import User

class TransactionListCreateView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]
    def get(self, request):
        transactions = Transaction.objects.all()
        serializer = TransactionSerializer(transactions, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = TransactionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def get(self, request):
        queryset = Transaction.objects.all()

        category = request.GET.get('category')
        type = request.GET.get('type')

        if category:
            queryset = queryset.filter(category=category)
        if type:
            queryset = queryset.filter(type=type)

        serializer = TransactionSerializer(queryset, many=True)
        return Response(serializer.data)

class TransactionDetailView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    def get_object(self, pk):
        try:
            return Transaction.objects.get(pk=pk)
        except Transaction.DoesNotExist:
            return None

    def get(self, request, pk):
        transaction = self.get_object(pk)
        if not transaction:
            return Response({'error': 'Not found'}, status=404)

        serializer = TransactionSerializer(transaction)
        return Response(serializer.data)

    def put(self, request, pk):
        transaction = self.get_object(pk)
        serializer = TransactionSerializer(transaction, data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

    def delete(self, request, pk):
        transaction = self.get_object(pk)
        transaction.delete()
        return Response({'message': 'Deleted'}, status=204)

class TransactionListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        # Admin → all data
        if user.groups.filter(name='Admin').exists():
            queryset = Transaction.objects.all()

        # Analyst → all users data (important change 🔥)
        elif user.groups.filter(name='Analyst').exists():
            queryset = Transaction.objects.all()

        # Viewer → only own data
        else:
            queryset = Transaction.objects.filter(user=user)

        serializer = TransactionSerializer(queryset, many=True)
        return Response(serializer.data)
    
class SummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        # Admin & Analyst → all users data
        if user.groups.filter(name__in=['Admin', 'Analyst']).exists():
            queryset = Transaction.objects.all()

        # Viewer → only own data
        else:
            queryset = Transaction.objects.filter(user=user)

        income = queryset.filter(type='income').aggregate(Sum('amount'))['amount__sum'] or 0
        expense = queryset.filter(type='expense').aggregate(Sum('amount'))['amount__sum'] or 0

        return Response({
            "role": user.groups.first().name,
            "total_income": income,
            "total_expense": expense,
            "balance": income - expense
        })

class RegisterView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]
    
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response({"message": "User created"}, status=201)

        return Response(serializer.errors, status=400)
    
class FilterTransactionView(APIView):
    permission_classes = [IsAuthenticated, IsAnalyst]

    def get(self, request):
        user = request.user
        if user.groups.filter(name='Analyst').exists():
            queryset = Transaction.objects.all()
        else:
            queryset = Transaction.objects.filter(user=user)

        category = request.GET.get('category')
        type = request.GET.get('type')

        if category:
            queryset = queryset.filter(category=category)
        if type:
            queryset = queryset.filter(type=type)

        serializer = TransactionSerializer(queryset, many=True)
        return Response(serializer.data)


class UserWiseSummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):

        # Only Analyst/Admin allowed
        if not request.user.groups.filter(name__in=['Admin', 'Analyst']).exists():
            return Response({"error": "Not allowed"}, status=403)

        users = User.objects.all()
        data = []

        for user in users:
            income = Transaction.objects.filter(user=user, type='income') \
                .aggregate(Sum('amount'))['amount__sum'] or 0

            expense = Transaction.objects.filter(user=user, type='expense') \
                .aggregate(Sum('amount'))['amount__sum'] or 0

            data.append({
                "username": user.username,
                "income": income,
                "expense": expense,
                "balance": income - expense
            })

        return Response(data)