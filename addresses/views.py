
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Address
from .serializers import AddressSerializer

class AddAddressAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = AddressSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save(
                user=request.user
            )

            return Response(
                serializer.data,
                status=201
            )

        return Response(
            serializer.errors,
            status=400
        )

class AddressListAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        addresses = Address.objects.filter(
            user=request.user
        )

        serializer = AddressSerializer(
            addresses,
            many=True
        )

        return Response(serializer.data)

class UpdateAddressAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def patch(self, request, address_id):

        try:

            address = Address.objects.get(
                id=address_id,
                user=request.user
            )

        except Address.DoesNotExist:

            return Response(
                {
                    'error': 'Address not found'
                },
                status=404
            )

        serializer = AddressSerializer(
            address,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=400
        )

class DeleteAddressAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def delete(self, request, address_id):

        try:

            address = Address.objects.get(
                id=address_id,
                user=request.user
            )

        except Address.DoesNotExist:

            return Response(
                {
                    'error': 'Address not found'
                },
                status=404
            )

        address.delete()

        return Response(
            {
                'message': 'Address deleted successfully'
            }
        )

