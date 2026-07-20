
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('api/', include('students.urls')),
    path('admin/', admin.site.urls),
]
