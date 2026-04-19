from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('list/', views.transaction_list, name='transaction_list'),
    path('process/<int:job_id>/', views.process_payment, name='process_payment'),
]
