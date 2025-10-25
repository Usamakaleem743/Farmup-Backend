from django.urls import path
from .views import PingsView, PingDetailView

urlpatterns = [
    path('', PingsView.as_view(), name='pings'),
    path('<int:ping_id>/', PingDetailView.as_view(), name='ping-detail'),
]


