from django.conf.urls import url
from consultant import views

urlpatterns = [
    url('consultant/',views.consultant),
    url('manageconsultantadmin/',views.mancons),
    url('accept/(?P<idd>\w+)',views.approve),
    url('reject/(?P<idd>\w+)',views.reject)
]