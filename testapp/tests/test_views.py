from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculator
import json

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator = Calculator.objects.create()
        self.calculator_url = reverse('calculator')
            
    def test_get_endpoint(self):
        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)
            
    def test_post_endpoint_add_positive(self):
        data = {'num1': 5.5, 'num2': 2.5, 'operation': 'add'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 8.0)

    def test_post_endpoint_add_positive_negative(self):
        data = {'num1': 10.0, 'num2': -3.0, 'operation': 'add'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 7.0)

    def test_post_endpoint_add_invalid_operand(self):
        data = {'num1': 5.0, 'num2': 'abc', 'operation': 'add'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_post_endpoint_add_malformed_request(self):
        response = self.client.post(self.calculator_url, {}, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_post_endpoint_subtract_positive(self):
        data = {'num1': 10.5, 'num2': 5.2, 'operation': 'subtract'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.3)

    def test_post_endpoint_subtract_positive_negative(self):
        data = {'num1': 10.0, 'num2': -5.0, 'operation': 'subtract'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 15.0)

    def test_post_endpoint_subtract_invalid_operand1(self):
        data = {'num1': 'abc', 'num2': 5.0, 'operation': 'subtract'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_post_endpoint_subtract_missing_operand2(self):
        data = {'num1': 10.0, 'operation': 'subtract'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_post_endpoint_multiply_positive(self):
        data = {'num1': 2.5, 'num2': 4.0, 'operation': 'multiply'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 10.0)

    def test_post_endpoint_multiply_positive_negative(self):
        data = {'num1': 3.2, 'num2': -2.0, 'operation': 'multiply'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -6.4)

    def test_post_endpoint_multiply_invalid_operand(self):
        data = {'num1': 'abc', 'num2': 2.0, 'operation': 'multiply'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_post_endpoint_multiply_missing_operands(self):
         data = {'num1': 5.0, 'operation': 'multiply'}
         response = self.client.post(self.calculator_url, data, format='json')
         self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_post_endpoint_divide_positive(self):
        data = {'num1': 10.0, 'num2': 2.0, 'operation': 'divide'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.0)

    def test_post_endpoint_divide_negative_positive(self):
        data = {'num1': -10.0, 'num2': 2.0, 'operation': 'divide'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -5.0)

    def test_post_endpoint_divide_by_zero(self):
        data = {'num1': 10.0, 'num2': 0.0, 'operation': 'divide'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Cannot divide by zero", str(response.data))

    def test_post_endpoint_divide_invalid_dividend(self):
        data = {'num1': 'abc', 'num2': 2.0, 'operation': 'divide'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_delete_endpoint(self):
        self.calculator.result = 10.0
        self.calculator.save()
        response = self.client.delete(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

    def test_calculator_persists_result(self):
        data = {'num1': 5.0, 'num2': 5.0, 'operation': 'add'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 10.0)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 10.0)

    def test_calculator_retrieves_result(self):
        data = {'num1': 10.0, 'num2': 2.0, 'operation': 'multiply'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 20.0)

        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 20.0)

    def test_calculator_rejects_invalid_calculation(self):
        data = {'num1': 'abc', 'num2': 2.0, 'operation': 'add'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 0.0)  # Previous value