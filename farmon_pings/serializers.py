from rest_framework import serializers
from .models import FarmonPingsModel, FarmonPingNotificationsModel


class PingNotificationSerializer(serializers.ModelSerializer):
    ping_id = serializers.IntegerField(source='ping.id', read_only=True)
    
    class Meta:
        model = FarmonPingNotificationsModel
        fields = ['ping_id', 'produce_name', 'farm_id', 'farm_name', 'creation_date', 'is_read']
        read_only_fields = ['creation_date']


class PingSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = FarmonPingsModel
        fields = ['id', 'search_term', 'starred_farm', 'radius']
        
    def create(self, validated_data):
        # User is set from the request in the view
        return FarmonPingsModel.objects.create(**validated_data)


