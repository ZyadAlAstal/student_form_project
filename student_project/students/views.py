from django.shortcuts import render, redirect
from .forms import StudentForm
from .models import Student
from django.shortcuts import get_object_or_404
from django.contrib import messages



def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Student data saved successfully.")
            return redirect('add_student')  
    else:
        form = StudentForm()

    return render(request, 'students/add_student.html', {'form': form})


def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})

def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    student.delete()
    return redirect('student_list')