from django.shortcuts import render
from status.models import Status
import datetime
from assigned_works.models import AssignedWorks
# Create your views here.


def status(request):
    ss = request.session["uid"]
    ab=AssignedWorks.objects.filter(cons_id=ss)
    context={
        'a':ab
    }
    if request.method == "POST":
        obj=Status()
        obj.work_id=request.POST.get('assg')
        obj.cons_id=ss
        obj.status=request.POST.get('status')
        obj.date = datetime.datetime.today()
        obj.time = datetime.datetime.now()
        obj.save()
    return render(request,'status/status.html',context)


def compworkuser(request):
    obj = Status.objects.all()
    context = {
        'ab': obj
    }
    return render(request,'status/viewcompletedworkuser.html',context)


def workadm(request):
    obj = AssignedWorks.objects.all()
    context = {
        'ab': obj
    }
    return render(request,'status/viewworkadmin.html',context)


def userstatus(request):
    obj = AssignedWorks.objects.all()
    context = {
        'ab': obj
    }
    return render(request,'status/userstatus.html',context)