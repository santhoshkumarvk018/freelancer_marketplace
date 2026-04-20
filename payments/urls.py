from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('list/', views.transaction_list, name='transaction_list'),
    path('initiate/<int:job_id>/', views.initiate_payment, name='initiate_payment'),
    path('callback/', views.payment_callback, name='payment_callback'),
    path('mock-success/<int:transaction_id>/', views.mock_payment_success, name='mock_success'),
]
