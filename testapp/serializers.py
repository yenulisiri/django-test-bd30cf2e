from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculator

class CalculatorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculator
        fields = ['id', 'result']  # Include 'id' field

    def create(self, validated_data):
        return Calculator.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.result = validated_data.get('result', instance.result)
        instance.save()
        return instance

class OperationSerializer(serializers.Serializer):
    num1 = serializers.FloatField(required=True)
    num2 = serializers.FloatField(required=True)
    operation = serializers.ChoiceField(choices=['add', 'subtract', 'multiply', 'divide'], required=True)