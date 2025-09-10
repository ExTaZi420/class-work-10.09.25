from django.shortcuts import render, HttpResponse, redirect
from .forms import Faculter


def index(request):
    return render(request, 'index.html')


def userForm(request):
    name = request.POST.get('InpName', "Неизвестный")
    date = request.POST.get('UserDate')
    email = request.POST.get('InpEmail')
    student = request.POST.getlist('stud')
    name1 = request.POST.get('InpName1')
    age = request.POST.get('InpAge')
    cource = request.POST.get('InpCource')
    return HttpResponse(f"{name}, {date}, {email}, {student}, {name1}, {age}, {cource}")


# def django_forms(request):
#     form = Faculter()
#     return render(request, 'df.html', {"form":form})

def forms_django(request):
    if request.method == "POST":
        name = request.POST.get("name")
        hours = request.POST.get("hours")
        return HttpResponse(f"{name} {hours}")
    else:
        userForm = Faculter()
        return render(request, 'df.html', {"form":userForm})