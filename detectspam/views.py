# from django.shortcuts import render
# from detectspam.models import Message
# # Create your views here.
#
# import re
# from django.http import HttpResponse, HttpResponseRedirect
#
#
# def contains_ip_address(link):
#     # Regular expression to match IPv4 and IPv6 addresses
#     ip_pattern = re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b|\b(?:[0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4}\b')
#
#     # Check if the link contains an IP address
#     return bool(re.search(ip_pattern, link))
#
# def detect_url_length(url):
#     if len(url) < 20:
#         return "0"
#     elif 20 <= len(url) <= 50:
#         return "1"
#     else:
#         return "2"
# def contains_at_symbol(url):
#     res=''
#     if '@' in url:
#         res='1'
#     else:
#         res='0'
#
#     return res
# import requests
#
# def is_redirecting(url):
#     try:
#         response = requests.head(url, allow_redirects=True)
#         if response.is_redirect:
#             return 1
#         else:
#             return 0
#     except requests.RequestException as e:
#         # print(f"Error: {e}")
#         return 0
# from urllib.parse import urlparse
#
# def is_subdomain(url):
#     tlds = ['com', 'org', 'net', 'edu', 'gov', 'mil', 'int']
#     parsed_url = urlparse(url)
#     domain = parsed_url.netloc.split('.')  # Split the domain into parts
#     if len(domain) > 3:
#         return "1"
#     else:
#         return "0"
#
#
# from selenium import webdriver
# from selenium.webdriver.chrome.options import Options
#
# def check_popup(link):
#     chrome_options = Options()
#     chrome_options.add_argument("--headless")
#     driver = webdriver.Chrome(options=chrome_options)
#     res='0'
#     try:
#         driver.get(link)
#         alert = driver.switch_to.alert
#         res='1'
#     except:
#         res='0'
#     finally:
#         driver.quit()
#     return res
#
#
# from Phishing import settings
# from pandas import read_excel
# from sklearn.tree import DecisionTreeClassifier
#
# '''
# from keras.layers import Conv1D, MaxPooling1D, Flatten, Dense
# from keras.models import Sequential
# import pandas as pd
# from spam_link import settings
# df = pd.read_excel(str(settings.BASE_DIR)+str(settings.STATIC_URL)+"spamdb.xlsx")
# X = df.iloc[:, 0:5].values
# y = df.iloc[:, 5].values
# X = X.reshape(X.shape[0], X.shape[1], 1)
# num_classes=2
# model = Sequential()
#
# # Convolutional Layer
# model.add(Conv1D(filters=64, kernel_size=3, activation='relu', input_shape=(X.shape[1], 1)))
# # MaxPooling Layer
# model.add(MaxPooling1D(pool_size=2))
# # Flatten Layer
# model.add(Flatten())
# # Fully Connected (Dense) Layer
# model.add(Dense(100, activation='relu'))
# # Output Layer
# model.add(Dense(num_classes, activation='softmax'))  # num_classes is the number of output classes
#
# # Compile the model
# model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
# from sklearn.model_selection import train_test_split
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.1)
# model.fit(X_train, y_train, epochs=10, batch_size=64, validation_data=(X_test, y_test))
#
# '''
#
#
# # def detection(request):
# #     if request.method == 'GET':
# #         ur = request.GET.get('url')  # get URL from query parameter
# #         if not ur:
# #             return HttpResponse("URL parameter is missing.")
# #
# #         print("URL:", ur)
# #
# #         cont_ip = contains_ip_address(ur)
# #         url_len = detect_url_length(ur)
# #         url_at = contains_at_symbol(ur)
# #         url_isredir = is_redirecting(ur)
# #         url_subd = is_subdomain(ur)
# #
# #         imgpath = str(settings.BASE_DIR) + str(settings.STATIC_URL) + "spamdb.xlsx"
# #         data = read_excel(imgpath, "Sheet1")
# #         X = data.iloc[:, 0:5].values
# #         y = data.iloc[:, 5].values
# #         dtc = DecisionTreeClassifier()
# #         dtc.fit(X, y)
# #         test = [int(cont_ip), int(url_len), int(url_at), int(url_isredir), int(url_subd)]
# #         y_pred = dtc.predict([test])
# #
# #         res = 'Spam' if y_pred[0] == 1 else 'Not a Spam Link'
# #         return HttpResponse(res)
# #
# #     return HttpResponse("Only GET method is supported.")
#
#
# def detect_spam_link(ur):
#     cont_ip = contains_ip_address(ur)
#     url_len = detect_url_length(ur)
#     url_at = contains_at_symbol(ur)
#     url_isredir = is_redirecting(ur)
#     url_subd = is_subdomain(ur)
#
#     imgpath = str(settings.BASE_DIR) + str(settings.STATIC_URL) + "spamdb.xlsx"
#     data = read_excel(imgpath, "Sheet1")
#     X = data.iloc[:, 0:5].values
#     y = data.iloc[:, 5].values
#     dtc = DecisionTreeClassifier()
#     dtc.fit(X, y)
#     test = [int(cont_ip), int(url_len), int(url_at), int(url_isredir), int(url_subd)]
#     y_pred = dtc.predict([test])
#
#     return 'Spam' if y_pred[0] == 1 else 'Not a Spam Link'
#
#
#
# def detection(request):
#     if request.method == 'GET':
#         ur = request.GET.get('url')
#         if not ur:
#             return HttpResponse("URL parameter is missing.")
#         return HttpResponse(detect_spam_link(ur))
#     return HttpResponse("Only GET method is supported.")
#
# import re
#
# def is_link(message):
#     url_pattern = re.compile(
#         r'^(https?:\/\/)?'  # protocol (optional)
#         r'(([a-zA-Z0-9\-]+\.)+[a-zA-Z]{2,})'  # domain name
#         r'|localhost|'  # localhost
#         r'\d{1,3}(\.\d{1,3}){3}|'  # IPv4 address
#         # fragment identifier (optional)
#     )
#     return url_pattern.match(message) is not None
#
#
# from django.shortcuts import render, redirect
# from .models import Message
# from django.urls import reverse
#
# def message(request, idd):
#     ss = request.session['u_id']
#     if request.method == 'POST':
#         obj = Message()
#         obj.message = request.POST.get('msg')
#         obj.sender_id = ss
#         obj.rec_id = idd
#         obj.status = 'pending'
#
#         if is_link(obj.message):
#             obj.status=detection(obj.message)
#             # request.session['link'] = obj.message  # Store the link in the session
#             # return HttpResponseRedirect(reverse('detection'))  # Redirect to detection view
#         obj.save()
#     return render(request, 'detectspam/message.html')
#
#
# def view_msg(request):
#     ob = Message.objects.all()
#     context = {
#         'x':ob
#     }
#     return render(request, 'detectspam/view_msg.html', context)


from django.shortcuts import render
from django.http import HttpResponse
from detectspam.models import Message
from urllib.parse import urlparse
import re
import requests
from pandas import read_excel
from sklearn.tree import DecisionTreeClassifier
from Phishing import settings


def contains_ip_address(link):
    ip_pattern = re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b|\b(?:[0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4}\b')
    return bool(re.search(ip_pattern, link))


def detect_url_length(url):
    if len(url) < 20:
        return "0"
    elif 20 <= len(url) <= 50:
        return "1"
    else:
        return "2"


def contains_at_symbol(url):
    return '1' if '@' in url else '0'


def is_redirecting(url):
    try:
        response = requests.head(url, allow_redirects=True)
        return 1 if response.is_redirect else 0
    except requests.RequestException:
        return 0


def is_subdomain(url):
    parsed_url = urlparse(url)
    domain_parts = parsed_url.netloc.split('.')
    return "1" if len(domain_parts) > 3 else "0"


# ✅ Reusable helper function
def detect_spam_link(ur):
    cont_ip = contains_ip_address(ur)
    url_len = detect_url_length(ur)
    url_at = contains_at_symbol(ur)
    url_isredir = is_redirecting(ur)
    url_subd = is_subdomain(ur)

    path = str(settings.BASE_DIR) + str(settings.STATIC_URL) + "spamdb.xlsx"
    data = read_excel(path, "Sheet1")
    X = data.iloc[:, 0:5].values
    y = data.iloc[:, 5].values

    dtc = DecisionTreeClassifier()
    dtc.fit(X, y)

    features = [int(cont_ip), int(url_len), int(url_at), int(url_isredir), int(url_subd)]


    print("url features")
    print(features)

    prediction = dtc.predict([features])

    return 'Not a Spam Link' if prediction[0] == 1 else 'Spam'


# def detection(request):
#     res = ''
#     if request.method == 'POST':
#         ur = request.POST.get('link')
#         if ur:
#             res = detect_spam_link(ur)
#     return render(request, 'detectspam/index.html', {'res': res})

import socket
import requests
import datetime

from assigned_works.models import AssignedWorks


import openai

api_key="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"
openai.api_key = api_key
def chat_with_gpt(prompt):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",  # Use "gpt-3.5-turbo" for a lighter model
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=250,  # Limit the length of the response
            temperature=0.7,  # Controls creativity (0-1)
        )
        return response['choices'][0]['message']['content'].strip()
    except Exception as e:
        return f"An error occurred: {e}"

def detection(request,idd):
    res = ''
    geo_info=''
    # if request.method == 'POST':
    ob=AssignedWorks.objects.get(work_id=idd)
        # ur = request.POST.get('link')


    ur = str(ob.work)


    if ur:

        aires=chat_with_gpt("is "+ ur +" a spam link")

        print("hello")

        print(aires)

        res = detect_spam_link(ur)
        print(res)
        oc=AssignedWorks.objects.get(work_id=idd)
        oc.statuses=aires
        oc.date = datetime.datetime.today()
        oc.time = datetime.datetime.now()
        oc.save()

        try:
            url = ur
            ip = socket.gethostbyname(url.replace("https://", "").replace("http://", "").split('/')[0])
            geo_info = requests.get(f"https://ipinfo.io/{ip}/json").json()
            print(geo_info)
            print(res)
        except:
            pass

        # if aires == 'Not a Spam Link':
        #
        #
        #
        #     # url = "https://example.com"
        #     # ip = socket.gethostbyname(url.replace("https://", "").replace("http://", "").split('/')[0])
        #     # geo_info = requests.get(f"https://ipinfo.io/{ip}/json").json()
        #     # print(geo_info)
        #     url = ur
        #     ip = socket.gethostbyname(url.replace("https://", "").replace("http://", "").split('/')[0])
        #     geo_info = requests.get(f"https://ipinfo.io/{ip}/json").json()
        #     print(geo_info)
        #     print(res)
        # else:
        #     pass
        return render(request, 'detectspam/index.html', {'res': aires,'loc':geo_info})



def is_link(message):
    url_pattern = re.compile(
        r'^(https?:\/\/)?'
        r'(([a-zA-Z0-9\-]+\.)+[a-zA-Z]{2,})'
        r'|localhost|'
        r'\d{1,3}(\.\d{1,3}){3}'
    )
    return url_pattern.match(message) is not None


def message(request, idd):
    ss = request.session['u_id']
    if request.method == 'POST':
        msg = request.POST.get('msg')
        obj = Message(message=msg, sender_id=ss, rec_id=idd, status='pending')

        if is_link(msg):
            obj.status = detect_spam_link(msg)

        obj.save()
    return render(request, 'detectspam/message.html')


def view_msg(request):
    ob = Message.objects.all()
    context = {'x': ob}
    return render(request, 'detectspam/view_msg.html', context)
