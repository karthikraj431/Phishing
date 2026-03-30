from django.conf.urls import url
from temporary_user import views

urlpatterns = [
    url('tt/',views.ttt),
    url('wr/',views.assigned),
    url('st/',views.statustemp),
    url('tr/',views.ttt)


]