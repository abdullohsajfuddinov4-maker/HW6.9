from django.urls import path
from .views import ListCreateAPIView ,DetailPhoneAPIView

urlpatterns = [
    path('no_pk/',ListCreateAPIView.as_view()),
    path('pk/<int:pk>/',DetailPhoneAPIView.as_view())
]