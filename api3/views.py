from .models import Section
from rest_framework import generics , mixins
from .serializers import SectionSerializer


class SectionListCreateAPI(
    generics.GenericAPIView,
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
):
    queryset = Section.objects.all()
    serializer_class = SectionSerializer

    def get(self, request, *args, **kwagrs):
        return self.list(request, *args, **kwagrs)
    
    def post(self, request, *args, **kwagrs):
        return self.create(request, *args, **kwagrs)
    
    

class SectionRetrieveUpdateDeleteAPI(
    generics.GenericAPIView,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
):

    queryset = Section.objects.all()
    serializer_class = SectionSerializer

    def get(self, request, *args, **kwagrs):
        return self.retrieve(request, *args, **kwagrs)

    def put(self, request, *args, **kwagrs):
        return self.update(request, *args, **kwagrs)

    def delete(self, request, *args, **kwagrs):
        return self.destroy(request, *args, **kwagrs
)