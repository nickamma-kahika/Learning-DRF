from rest_framework.decorators import api_view , permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny


#public view accessible to everyone

@api_view(['GET'])
@permission_classes([AllowAny])
def public_view(request):
    return Response({"This is public view which is accessible to everyone"})

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def private_view(request):
    return Response({"This is private view which is only accessible to authenticated users"})
