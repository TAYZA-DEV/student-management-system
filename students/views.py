from django.shortcuts import render

def home(request):
    title = 'Student Management System'
    message = 'Welcome to the Student Management System!'
    students = []  # Example list of students
    context = {
        'title': title,
        'message': message,
        'students': students
    }
    return render(request, 'students/home.html', context)

