from django.conf.urls import url
from feedback import views

urlpatterns = [
    url('feedback/',views.feedback),
    url('viewfeedbackadmin/',views.fbadm),
    url('viewfeedbackconsultant/',views.fbcons)

]