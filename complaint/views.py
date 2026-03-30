from django.shortcuts import render
from complaint.models import Complaint
import datetime
# Create your views here.


def complaint(request):
    ss=request.session["uid"]
    if request.method == "POST":
        obj=Complaint()
        obj.user_id=ss
        obj.complaint=request.POST.get('comp')
        obj.reply="Pending"
        obj.date=datetime.datetime.today()
        obj.time=datetime.datetime.now()
        obj.save()
    return render(request,'complaint/complaint.html')


def comp_reply(request):
    obj = Complaint.objects.all()
    context = {
        'ab': obj
    }
    return render(request,'complaint/viewcomplaintsandreplyadmin.html',context)


def reply(request,idd):
    if request.method == "POST":
        obj = Complaint.objects.get(complaint_id=idd)
        obj.reply = request.POST.get('comp')
        obj.save()
    return render(request,'complaint/reply.html')


def user_reply(request):
    ss=request.session['uid']
    obj = Complaint.objects.filter(user_id=ss)
    context = {
        'ab': obj
    }
    return render(request,'complaint/viewreplyuser.html',context)