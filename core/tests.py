from django.test import TestCase
from django.contrib.auth.models import User
from .models import Course, Student, Grade

class CoreModelsTest(TestCase):
    def setUp(self):
        teacher = User.objects.create(username='t1', is_staff=True)
        student_user = User.objects.create(username='s1')
        course = Course.objects.create(name='Math', teacher=teacher)
        Student.objects.create(user=student_user, course=course)
        Grade.objects.create(student=Student.objects.first(), course=course, marks=90, grade='A')

    def test_grade_created(self):
        self.assertEqual(Grade.objects.count(), 1)
