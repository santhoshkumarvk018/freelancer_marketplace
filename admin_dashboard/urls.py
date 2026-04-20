from django.urls import path
from . import views

app_name = 'admin_dashboard'

urlpatterns = [
    path('', views.dashboard_view, name='dashboard'),
    path('users/', views.manage_users, name='manage_users'),
    path('users/toggle-block/<int:user_id>/', views.toggle_block_user, name='toggle_block'),
    path('jobs/', views.manage_jobs, name='manage_jobs'),
    path('jobs/delete/<int:job_id>/', views.delete_job, name='delete_job'),
    path('bids/', views.manage_bids, name='manage_bids'),
    path('bids/delete/<int:bid_id>/', views.delete_bid, name='delete_bid'),
    path('messages/', views.monitor_messages, name='monitor_messages'),
    path('payments/', views.monitor_payments, name='monitor_payments'),
]
