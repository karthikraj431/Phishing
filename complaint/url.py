from django.conf.urls import url
from complaint import views

urlpatterns = [
    url('complaint/',views.complaint),
    url('reply/(?P<idd>\w+)',views.reply),
    url('viewandreplycomplaints/',views.comp_reply),
    url('viewreplyuser/',views.user_reply)
]