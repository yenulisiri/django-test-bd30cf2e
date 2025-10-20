from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculator
from testapp.serializers import CalculatorSerializer, OperationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator = Calculator.objects.create()
            
    def test_serializer_valid_data(self):
        data = {'result': 10.0}
        serializer = CalculatorSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculator = serializer.save()
        self.assertEqual(calculator.result, 10.0)

    def test_serializer_update_valid_data(self):
        data = {'result': 20.0}
        serializer = CalculatorSerializer(self.calculator, data=data)
        self.assertTrue(serializer.is_valid())
        calculator = serializer.save()
        self.assertEqual(calculator.result, 20.0)
            
    def test_operation_serializer_valid_data(self):
        data = {'num1': 5.0, 'num2': 2.5, 'operation': 'add'}
        serializer = OperationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.validated_data['num1'], 5.0)
        self.assertEqual(serializer.validated_data['num2'], 2.5)
        self.assertEqual(serializer.validated_data['operation'], 'add')

    def test_serializer_invalid_data(self):
        data = {'result': 'abc'}
        serializer = CalculatorSerializer(data=data)
        self.assertFalse(serializer.is_valid())

    def test_operation_serializer_invalid_data(self):
        data = {'num1': 'abc', 'num2': 2.5, 'operation': 'add'}
        serializer = OperationSerializer(data=data)
        self.assertFalse(serializer.is_valid())

        data = {'num1': 5.0, 'num2': 2.5, 'operation': 'invalid'}
        serializer = OperationSerializer(data=data)
        self.assertFalse(serializer.is_valid())

        data = {'num1': 5.0, 'operation': 'add'}
        serializer = OperationSerializer(data=data)
        self.assertFalse(serializer.is_valid())