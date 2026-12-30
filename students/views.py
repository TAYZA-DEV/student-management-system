from django.shortcuts import render, redirect, get_object_or_404
from students.models import Student

from django.core.validators import validate_email
from django.core.exceptions import ValidationError

from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import StudentSerializer

# Learning: passing context variables (title, message, students) to the template (home.html)
def home(request):
    title = 'Student Management System'
    message = 'Welcome to the Student Management System!'
    error = ''

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        age = request.POST.get('age', '')
        email = request.POST.get('email', '').strip()

        is_valid = True

        if not name:
            error = 'Name is required.'
            is_valid = False

        elif not age:
            error = 'Age is required.'
            is_valid = False
        elif not age.isdigit():
            error = 'Age must be a positive number.'
            is_valid = False
        elif int(age) <= 0:
            error = 'Age must be greater than zero.'
            is_valid = False
        elif not email:
            error = 'Emial is required.'
            is_valid = False
        else:    
            try:
                validate_email(email)
            except ValidationError:
                error = 'Invalid email address.'
                is_valid = False
            
        if is_valid:
            student = Student(
                name=name,
                age=int(age),
                email=email
            )
            student.save()
            return redirect('home')

    students = Student.objects.all()
    context = {
        'title': title,
        'message': message,
        'students': students,
        'error': error
    }
    return render(request, 'students/home.html', context)

def student_list(request):
    students = Student.objects.all()
    context = {
        'students': students
    }
    return render(request, 'students/student_list.html', context)

def student_detail(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    context = {
        'student': student
    }
    return render(request, 'students/student_detail.html', context)

def student_update(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    error=''

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        age = request.POST.get('age', '')
        email = request.POST.get('email', '').strip()

        is_valid = True

        if not name:
            error = 'Name is required.'
            is_valid = False

        elif not age or not age.isdigit() or int(age)<= 0:
            error = 'Age must be a positive integer.'
            is_valid = False

        elif not email:
            error = 'Email is required.'
            is_valid = False
        else:
            try:
                validate_email(email)
            except ValidationError:
                error = 'Invalid email address'
                is_valid = False
            
        if is_valid:
            student.name = name
            student.age = int(age)
            student.email = email
            student.save()
            return redirect('student_detail', student_id=student.id)

    return render(request, 'students/student_update.html', { 'student': student, 'error': error})

def student_delete(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(
        request,
        'students/student_delete.html',
        {'student': student}
    )

@api_view(['GET', 'POST'])
def student_api(request):
    if request.method == 'POST':
        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)
    students = Student.objects.all()
    serializer = StudentSerializer(students, many=True)
    return Response(serializer.data)

@api_view(['PUT', 'PATCH'])
def student_update_api(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    serializer = StudentSerializer(
        student,
        data=request.data,
        partial=(request.method == 'PATCH')
    )

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=200)

    return Response(serializer.errors, status=400)

@api_view(['DELETE'])
def student_delete_api(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    student.delete()
    return Response(status=204)