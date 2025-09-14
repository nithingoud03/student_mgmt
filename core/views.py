from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Student, Course, Attendance, Grade

@login_required
def dashboard(request):
    if request.user.is_staff:
        courses = Course.objects.filter(teacher=request.user)
        return render(request, 'core/teacher_dashboard.html', {'courses': courses})
    else:
        try:
            student = Student.objects.get(user=request.user)
        except Student.DoesNotExist:
            messages.warning(request, 'Student profile not found. Contact admin.')
            return render(request, 'core/student_dashboard.html', {})
        attendance = Attendance.objects.filter(student=student).order_by('-date')[:50]
        grades = Grade.objects.filter(student=student)
        return render(request, 'core/student_dashboard.html', {'student': student, 'attendance': attendance, 'grades': grades})

@login_required
def mark_attendance(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    if request.user != course.teacher and not request.user.is_superuser:
        messages.error(request, 'Not authorized to mark attendance for this course.')
        return redirect('dashboard')
    students = Student.objects.filter(course=course)
    if request.method == 'POST':
        for st in students:
            status = True if request.POST.get(f'st_{st.id}') == 'on' else False
            Attendance.objects.create(student=st, course=course, status=status)
        messages.success(request, 'Attendance saved.')
        return redirect('dashboard')
    return render(request, 'core/mark_attendance.html', {'course': course, 'students': students})
