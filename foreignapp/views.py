from django.shortcuts import render,redirect
from foreignapp.models import Course
from foreignapp.models import Student


# Create your views here.
def home(request):
    return render(request,'home.html')

def course(request):
    return render(request,'course.html')

def student(request):
    courses=Course.objects.all()
    return render(request,'student.html',{'course':courses})

def add_course(request):
    if request.method=='POST':
        course_name=request.POST['course_name']
        fees=request.POST['course_fee']
        course=Course(course_name=course_name,fee=fees)
        course.save()
        return redirect("course")
    
def add_student(request):
    if request.method=='POST':
        student_name=request.POST['sname']
        student_address=request.POST['address']
        age=request.POST['age']
        jdate=request.POST['jdate']
        sel=request.POST['sel']
        print(sel)
        course1=Course.objects.get(id=sel)
        print(course1)
        student=Student(student_name=student_name,student_address=student_address,student_age=age,joining_date=jdate,courses=course1)
        student.save()
        return redirect("student")
    
    
    
def show_details(request):
    student=Student.objects.all()
    return render(request,'show_student.html',{"students":student})    

def edit(request,pk):
    student=Student.objects.get(id=pk)
    course=Course.objects.all()
    return render(request,'edit.html',{"stud":student,"course":course})

def edit_student(request,pk):
    if request.method=='POST':
        student=Student.objects.get(id=pk)
        student.student_name=request.POST['sname']
        student.student_address=request.POST['address']
        student.student_age=request.POST['age']
        student.joining_date=request.POST['jdate']
        sel=request.POST['sel']
        course1=Course.objects.get(id=sel)
        student.courses=course1
        student.save()
        return redirect('show_details')
    return render(request,'edit.html')

def deletepage(request,pk):
    std=Student.objects.get(id=pk)
    std.delete()
    return redirect('show_details')

