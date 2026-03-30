from django.shortcuts import render
from assigned_works.models import AssignedWorks
from status.models import Status
from consultant.models import Consultant
import datetime

# Create your views here.

def assigned_work(request):
    ss=request.session["uid"]
    if request.method == "POST":
        obj=AssignedWorks()
        obj.user_id=ss
        obj.work=request.POST.get('work')
        obj.description=request.POST.get('des')
        obj.statuses='pending'
        obj.cons_id=1
        obj.save()

    return render(request,'assigned_works/assignedwork.html')


def assigned_workadm(request):
    obj=AssignedWorks.objects.all()
    context={
        'ab':obj
    }
    return render(request,'assigned_works/viewassignedworkadmin.html',context)


def assigned_workcons(request):
    ss = request.session["uid"]
    obj = AssignedWorks.objects.filter(cons_id=ss)
    context = {
        'ab': obj
    }
    return render(request,'assigned_works/viewassignedworkconsultant.html',context)

def assign(request,idd):
    obj = Consultant.objects.all()
    context = {
        'ab': obj
    }
    if request.method == "POST":
        # obj = AssignedWorks.objects.get(work_id=idd)
        ob=Status()
        ob.cons_id = request.POST.get('stat')
        ob.work_id = idd
        ob.date = datetime.datetime.today()
        ob.time = datetime.datetime.now()
        ob.status = "Pending"
        ob.save()
        kk=request.POST.get('stat')
        obb = AssignedWorks.objects.filter(work_id=idd).update(cons_id=kk)
    return render(request,'assigned_works/assign.html',context)
