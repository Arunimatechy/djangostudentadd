from django.shortcuts import render ,redirect
from .models import Student


def student_list(request):
    students=Student.objects.all()
    return render (request,'student_list.html',{'students':students})

def add_student(request):
    if request.method == 'POST':
        Student.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            age=request.POST['age']
        )
       
        return redirect ('student_list')
    return render (request,'add_student.html')

def  delete_student(request,id):
      student=Student.objects.get(id=id)
      student.delete()
      return redirect('student_list')

def edit_student(request,id):
     student=Student.objects.get(id=id)
     if request.method == "POST":
            student.name=request.POST["name"]
            student.email=request.POST["email"]
            student.age=request.POST["age"]
            student.save()
            return redirect("student_list")
     return render(request,'edit_student.html',{'student':student})


# Create your views here.
