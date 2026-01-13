from django.urls import path
from .views import ListCreateAPIView ,DetailPhoneAPIView , SearchAPIView,PhoneList

urlpatterns = [
    path('no_pk/',ListCreateAPIView.as_view()),
    path('pk/<int:pk>/',DetailPhoneAPIView.as_view()),
    path('search/', SearchAPIView.as_view(), name='search'),
    path('1/', PhoneList.as_view(), name='search'),

]