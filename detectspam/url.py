from django.urls import path
from detectspam import views

urlpatterns = [
    path('spam/<int:idd>/', views.detection, name='detection'),
    path('msg/<int:idd>/', views.message, name='message'),
    path('vw/', views.view_msg, name='view_msg')
]
