from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculator
from .serializers import CalculatorSerializer, OperationSerializer

class CalculatorAPIView(APIView):
    def get(self, request):
        calculator = Calculator.objects.first()
        if not calculator:
            calculator = Calculator.objects.create()  # Create if it doesn't exist

        serializer = CalculatorSerializer(calculator)
        return Response(serializer.data)

    def post(self, request):
        serializer = OperationSerializer(data=request.data)
        if serializer.is_valid():
            num1 = serializer.validated_data['num1']
            num2 = serializer.validated_data['num2']
            operation = serializer.validated_data['operation']

            calculator = Calculator.objects.first()
            if not calculator:
                calculator = Calculator.objects.create()

            try:
                if operation == 'add':
                    result = calculator.add(num1, num2)
                elif operation == 'subtract':
                    result = calculator.subtract(num1, num2)
                elif operation == 'multiply':
                    result = calculator.multiply(num1, num2)
                elif operation == 'divide':
                    result = calculator.divide(num1, num2)
                else:
                    return Response({"error": "Invalid operation"}, status=status.BAD_REQUEST)

                calculator.result = result
                calculator.save()
                calculator_serializer = CalculatorSerializer(calculator)
                return Response(calculator_serializer.data, status=status.OK)

            except ValueError as e:
                return Response({"error": str(e)}, status=status.BAD_REQUEST)

        return Response(serializer.errors, status=status.BAD_REQUEST)

    def delete(self, request):  # Clear operation
        calculator = Calculator.objects.first()
        if not calculator:
            calculator = Calculator.objects.create()

        calculator.clear()
        calculator.save()
        serializer = CalculatorSerializer(calculator)
        return Response(serializer.data, status=status.OK)