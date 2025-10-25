from django.db import models
from django.contrib.auth import get_user_model

class FarmonPingsModel(models.Model):
    """Model for user pings - notifications for when specific produce becomes available"""
    
    user_model = get_user_model()
    user = models.ForeignKey(user_model, on_delete=models.CASCADE, related_name='pings', editable=False)
    search_term = models.CharField(max_length=100)  # The produce they're looking for
    starred_farm = models.BooleanField(default=False)  # Only notify for starred farms
    radius = models.IntegerField(null=True, blank=True)  # Search radius in miles (optional)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        
    def __str__(self):
        return f"{self.user.email} - {self.search_term}"


class FarmonPingNotificationsModel(models.Model):
    """Model for ping notifications - when a farm has produce that matches a user's ping"""
    
    ping = models.ForeignKey(FarmonPingsModel, on_delete=models.CASCADE, related_name='notifications')
    produce_name = models.CharField(max_length=100)
    farm_id = models.IntegerField()
    farm_name = models.CharField(max_length=100)
    creation_date = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-creation_date']
    
    def __str__(self):
        return f"Ping notification: {self.produce_name} at {self.farm_name}"
