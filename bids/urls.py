from django.urls import path
from . import views

app_name = 'bids'

urlpatterns = [
    path('submit/<int:job_id>/', views.submit_bid, name='submit_bid'),
    path('accept/<int:bid_id>/', views.accept_bid, name='accept_bid'),
    path('my-bids/', views.my_bids, name='my_bids'),
]
