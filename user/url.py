from django.conf.urls import url
from user import views

urlpatterns = [
    url('manageuseradmin/',views.manuser),
    url('user/',views.user),
    url('accept/(?P<idd>\w+)',views.approve),
    url('reject/(?P<idd>\w+)',views.reject)

]