from rest_framework import serializers
from .models import Student

class  StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        # fields = '__all__' # this will give all the fields including id 
        fields = ['id', 'name', 'age', 'city'] # this will give only the specified fields