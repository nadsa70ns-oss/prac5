from django.contrib import admin
from django.urls import path
from employees.views import get_employee

urlpatterns = [
    path('admin/', admin.site.urls),
    path('employees/', get_employee),
]