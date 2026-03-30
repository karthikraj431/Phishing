from django.conf.urls import url
from assigned_works import  views

urlpatterns=[
    url('assignedwork/',views.assigned_work),
    url('viewassignedworkadmin/',views.assigned_workadm),
    url('viewassignedworkconsultant/',views.assigned_workcons),
    url('assign/(?P<idd>\w+)', views.assign)
]