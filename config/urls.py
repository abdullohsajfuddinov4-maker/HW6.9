
from django.contrib import admin
from django.urls import path ,include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/',include('home1.urls')),
    path('api/v2/', include('home2.urls')),
]
