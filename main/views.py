from django.shortcuts import render, get_object_or_404
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Course, Student, Enrollment
from .serializers import CourseSerializer, StudentSerializer, EnrollmentSerializer




class CourseViewSet(ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

    filter_backends = [DjangoFilterBackend]

    filterset_fields = {
        'status': ['exact'],
        'price': ['gte', 'lte'],
    }

    @action(detail=True, methods=['get'])
    def students(self, request, pk=None):
        course = get_object_or_404(Course, pk=pk)

        students = Student.objects.filter(enrollments__course=course)

        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

class StudentViewSet(ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    @action(detail=True, methods=['get'])
    def courses(self, request, pk=None):
        student = get_object_or_404(Student, pk=pk)

        courses = Course.objects.filter(enrollments__student=student)

        serializer = CourseSerializer(courses, many=True)
        return Response(serializer.data)

class EnrollmentViewSet(ModelViewSet):
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer

    