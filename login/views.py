from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.contrib import messages  # Import messages framework
from login.models import Login


def login(request):
    if request.method == "POST":
        user = request.POST.get('user')
        password = request.POST.get('pass')
        obj = Login.objects.filter(username=user, password=password)

        for ob in obj:
            tp = ob.type
            uid = ob.uid
            request.session["uid"] = uid
            messages.success(request, "Successfully Logged In!")  # Success message

            if tp == "admin":
                return HttpResponseRedirect('/temp/admin/')
            elif tp == "user":
                return HttpResponseRedirect('/temp/client/')
            elif tp == "consultant":
                return HttpResponseRedirect('/temp/consult/')

        # If login fails
        messages.error(request, "Incorrect username and password")

    return render(request, 'login/login.html')  # Pass messages to the template
