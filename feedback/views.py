from django.shortcuts import render
from feedback.models import Feedback
import datetime
# Create your views here.


def feedback(request):
    ss=request.session["uid"]
    if request.method == "POST":
        obj=Feedback()
        obj.user_id=ss
        obj.feedback=request.POST.get('feed')
        obj.date = datetime.datetime.today()
        obj.time = datetime.datetime.now()
        obj.save()
    return render(request,'feedback/feedback.html')


def fbadm(request):
    obj = Feedback.objects.all()
    context = {
        'ab': obj
    }
    return render(request,'feedback/viewfeedbackadmin.html',context)


def fbcons(request):
    obj = Feedback.objects.all()
    context = {
        'ab': obj
    }
    return render(request,'feedback/viewfeedbackconsultant.html',context)