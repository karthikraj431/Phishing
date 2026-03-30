from django.conf.urls import url
from status import views

urlpatterns = [
    url('status/',views.status),
    url('viewcompletedworkuser/',views.compworkuser),
    url('viewworkadmin/',views.workadm),
    url('userstatusview/',views.userstatus)
]