from django.shortcuts import render
from consultant.models import Consultant
from login.models import Login
from django.core.files.storage import FileSystemStorage
# Create your views here.


def consultant(request):
    if request.method == "POST":
        obj=Consultant()
        obj.username = request.POST.get('user')
        obj.password = request.POST.get('pass')
        obj.name = request.POST.get('name')
        obj.dob = request.POST.get('dob')
        obj.phone_no = request.POST.get('phone')
        obj.email = request.POST.get('email')
        my_file = request.FILES['photo']
        fs = FileSystemStorage()
        fs.save(my_file.name, my_file)
        obj.photo = my_file.name
        my_file = request.FILES['resume']
        fv = FileSystemStorage()
        fv.save(my_file.name, my_file)
        obj.resume = my_file.name
        obj.result = "pending"
        obj.save()
    return render(request,'consultant/consultant.html')


def mancons(request):
    obj = Consultant.objects.all()
    context = {
        'ab': obj
    }
    return render(request,'consultant/manageconsultantadmin.html',context)


def approve(request,idd):
    obj=Consultant.objects.get(cons_id=idd)
    obj.result="Approved"
    obj.save()
    ob = Login()
    ob.username = obj.username
    ob.password = obj.password
    ob.type = "consultant"
    ob.uid = obj.cons_id
    ob.save()
    return mancons(request)


def reject(request,idd):
    obj=Consultant.objects.get(cons_id=idd)
    obj.result="Reject"
    obj.save()
    return mancons(request)