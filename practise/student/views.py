from django.shortcuts import render
from django.shortcuts import redirect
# Create your views here.

from django.http import HttpResponse
from django.http import JsonResponse

from django.http import Http404
def student_info(request):
    return HttpResponse(
        "<h1>Student Information: </h1>"
        "<p>Name: Harshit Sharma</h1"
        "<p>Course: BCA </p>"
        "<p>Roll no: 25</p>"
    )


def calculate(request):
    a = 20
    b = 30
    sum = a+b

    return HttpResponse(
        f"Sum = {sum}"
    )

def evenodd(request):
    a = 21
    if(a%2==0):
        return HttpResponse("given number is even")
    else:
        return HttpResponse("given number is odd")

def display_request(request):
    method = request.method
    path = request.path
    return HttpResponse(
        f"request method: {method}</br>"
        f"request path: {path}"
    )

def displayjson(request):
    method={
        "name":"Harshit",
        "age":20,
        "course":"BCA"
    }

    return JsonResponse(method)

def gocalculate(request):
    return redirect('calculate')

def studentname(request,name):
    return HttpResponse(f"Name: {name}")

def calculateuser(request,a,b):
    sum = a+b
    return HttpResponse(f"Sum: {sum}")

def search(request):
    course = request.GET.get('course','not provided')
    return HttpResponse(f"Course: {course}")

def home(request):
    return render(request,'student/home.html')


def studentdynamicdata(request):
    data={
       "name":"Harshit",
       "age":20,
       "course":"BTECH"
    }        
    return render(request,'student/studentdata.html',data)

def studentprofile(request):
    data = {
        "name":"Harshit",
        "age":21,
        "cgpa":8.8,
        "course":"BCA"
    }

    return render(request,'student/stdpro.html',data)

def result(request):
    marks = 50
    return render(request,'student/result.html',{'marks':marks})


def student_details(request,id):
    students={
        101:{'name':'Harshit','course':'BCA'},
        102:{'name':'Aryan','course':'BCA'},
        103:{'name':'Priya','course':'BCA'}
    }

    if id not in students:
        raise Http404("Student not found")
    data = {
        'id':id,
        'student':students[id]
    }

    return render(request,'student/student_details.html',data)


def about(request):
    return render(request,'student/about.html')



def search(request):

    course = request.GET.get('course')
    if(course):
        return HttpResponse(f"Searching for {course}")
    return render(request,'student/search.html')
