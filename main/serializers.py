from rest_framework import serializers
from .models import Course, Student, Enrollment

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'

    def validate_title(self, value):
        if not value.istitle():
            raise serializers.ValidationError("Title katta harf bilan boshlanishi kerak.")
        return value


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'

    def validate_email(self, value):
        if "@" not in value:
            raise serializers.ValidationError("Email da @ bo'lishi kerak.")
        return value

    def validate_age(self, age):
        if age < 18:
            raise serializers.ValidationError("Student kamida 18 yoshda bo'lishi kerak.")
        return age

class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = '__all__'

    def validate(self, data):
        if Enrollment.objects.filter(student=data['student'], course=data['course']).exists():
            raise serializers.ValidationError("Bu talaba allaqachon ushbu kursga yozilgan.")
        return data

    