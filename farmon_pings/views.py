from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .models import FarmonPingsModel
from .serializers import PingSerializer
import json


class PingsView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        """Get all pings for the authenticated user"""
        try:
            pings = FarmonPingsModel.objects.filter(user=request.user)
            serializer = PingSerializer(pings, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def post(self, request):
        """Create a new ping"""
        try:
            serializer = PingSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save(user=request.user)
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class PingDetailView(APIView):
    permission_classes = [IsAuthenticated]
    
    def delete(self, request, ping_id):
        """Delete a specific ping"""
        try:
            ping = FarmonPingsModel.objects.get(id=ping_id, user=request.user)
            ping.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except FarmonPingsModel.DoesNotExist:
            return Response({'error': 'Ping not found'}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
