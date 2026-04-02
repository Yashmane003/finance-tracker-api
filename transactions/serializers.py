
from rest_framework import serializers
from .models import Transaction
from django.contrib.auth.models import User ,Group

class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = '__all__'
        


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    role = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'password', 'role']

    def create(self, validated_data):
        role = validated_data.pop('role')

        # create user
        user = User.objects.create_user(**validated_data)

        # assign role
        group, _ = Group.objects.get_or_create(name=role)
        user.groups.add(group)

        return user