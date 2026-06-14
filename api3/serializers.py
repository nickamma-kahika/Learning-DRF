from .models import Section
from rest_framework import serializers

class SectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Section
        fields = ('id', 'standard', 'name')

