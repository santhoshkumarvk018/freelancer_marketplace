from django.urls import path
from . import views

app_name = 'chat'

urlpatterns = [
    path('<int:job_id>/<int:receiver_id>/', views.messages_list, name='messages_list'),
    path('<int:job_id>/', views.chat_redirect, name='chat_redirect'),
]
