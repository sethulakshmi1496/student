from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Student
from .forms import StudentForm


def student_list(request):
    """List all students with optional search and filter."""
    students = Student.objects.all()
    course_filter = request.GET.get('course_interest', '')
    search_query = request.GET.get('q', '')

    if course_filter:
        students = students.filter(course_interest=course_filter)

    if search_query:
        students = students.filter(name__icontains=search_query) | \
                   students.filter(email__icontains=search_query)

    course_choices = Student.COURSE_CHOICES

    context = {
        'students': students,
        'course_choices': course_choices,
        'selected_course': course_filter,
        'search_query': search_query,
        'total_count': Student.objects.count(),
        'filtered_count': students.count(),
    }
    return render(request, 'students/student_list.html', context)


def add_student(request):
    """Form to add a new student."""
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, f"Student '{form.cleaned_data['name']}' added successfully!")
            return redirect('student_list')
    else:
        form = StudentForm()

    return render(request, 'students/add_student.html', {'form': form})
