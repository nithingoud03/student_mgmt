from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from core.models import Course, Student, Grade

class Command(BaseCommand):
    help = 'Seed database with sample admin/teacher/student/course'

    def handle(self, *args, **options):
        if not User.objects.filter(username='admin').exists():
            admin = User.objects.create_superuser('admin', 'admin@example.com', 'adminpass')
            self.stdout.write(self.style.SUCCESS('Created superuser: admin/adminpass'))
        teacher, created = User.objects.get_or_create(username='teacher1', defaults={'email': 'teacher@example.com'})
        if created:
            teacher.set_password('password')
            teacher.is_staff = True
            teacher.save()
            self.stdout.write(self.style.SUCCESS('Created teacher: teacher1/password'))
        student_user, created = User.objects.get_or_create(username='student1', defaults={'email': 'student@example.com'})
        if created:
            student_user.set_password('password')
            student_user.save()
            self.stdout.write(self.style.SUCCESS('Created student: student1/password'))
        course, created = Course.objects.get_or_create(name='Computer Science 101', teacher=teacher)
        if not Student.objects.filter(user=student_user).exists():
            Student.objects.create(user=student_user, course=course)
        Grade.objects.get_or_create(student=Student.objects.get(user=student_user), course=course, marks=95, grade='A')
        self.stdout.write(self.style.SUCCESS('Seed data created.'))
