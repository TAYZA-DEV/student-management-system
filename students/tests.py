from rest_framework.test import APITestCase
from rest_framework import status
from .models import Student

class StudentAPITest(APITestCase):

    def test_student_list(self):
        response = self.client.get('/api/students/')

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )     

    def test_create_student(self):
        data = {
            'name': 'Test Student',
            'age': 25,
            'email': 'test@example.com'
        }

        response = self.client.post(
            '/api/students/',
            data,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(Student.objects.count(),1)

    def test_update_patch_student(self):
        student = Student.objects.create(
            name='Test Student',
            age=20,
            email='test@example.com'
        )

        data = {
            'age': 25
        }

        response = self.client.patch(
            f'/api/students/{student.id}/',
            data,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        student.refresh_from_db()

        self.assertEqual(student.age, 25)

    def test_update_put_student(self):
        student = Student.objects.create(
            name = 'Test Student',
            age = 20,
            email = 'test@example.com'
        )

        data = {
            'name': 'Update Student',
            'age': 25,
            'email': 'update@example.com'
        }

        response = self.client.put(
            f'/api/students/{student.id}/',
            data,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        student.refresh_from_db()

        self.assertEqual(student.name, 'Update Student')
        self.assertEqual(student.age, 25)
        self.assertEqual(student.email, 'update@example.com')

    def test_delete_student(self):
        student = Student.objects.create(
            name = 'Test Student',
            age = 25,
            email = 'test@example.com'
        )

        response = self.client.delete(
            f'/api/students/{student.id}/delete/',
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_204_NO_CONTENT
        )

        self.assertFalse(Student.objects.filter(id=student.id).exists())
        self.assertEqual(Student.objects.count(), 0)