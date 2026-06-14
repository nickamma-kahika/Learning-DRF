from .models import Teacher
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from .serializers import TeacherSerializer

#CRUD operations using APIView

class TeacherAPI(APIView):
    
    def get(self, request, pk=None) :

        if pk : 
            try:
                teacher = Teacher.objects.get(id=pk)
                serializer = TeacherSerializer(teacher)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except : 
                return Response(serializer.errors, status=status.HTTP_404_NOT_FOUND)
        else:
            teacher = Teacher.objects.all()
            serializer = TeacherSerializer(teacher, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)

    
    def post(self, request):
        serializer = TeacherSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def update(self,request,pk):

        try:
           teacher = Teacher.objects.get(id=pk)
        except Teacher.DoesNotExist: 
           return Response({"Error : Teacher not found"},status=status.HTTP_404_NOT_FOUND)

        serializer = TeacherSerializer(teacher, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self,request,pk):
        try:
            teacher = Teacher.objects.get(id=pk)
        except Teacher.DoesNotExist:
            return Response({"Error : Teacher not found"}, status=status.HTTP_404_NOT_FOUND)

        teacher.delete()
        return Response({"Message : Teacher deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
