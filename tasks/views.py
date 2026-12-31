from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from tasks.models import Project , Task
from tasks.serializers import ProjectSerializer,TaskSerializer
from rest_framework import status
from django.shortcuts import get_object_or_404
class ProjectListCreateView(APIView):

    def get(self,request):

        data = Project.objects.all()

        serializer = ProjectSerializer(data , many = True)

        return Response(serializer.data,status = status.HTTP_202_ACCEPTED)

    def post(self,request):

        serializer = ProjectSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response("Added successfully",status=status.HTTP_201_CREATED)
        return Response("Invalid data",status=status.HTTP_401_UNAUTHORIZED)


class ProjectRetrieveUpdateDeleteView(APIView):

    def get_object(self,pk):

        return get_object_or_404(Project , id = pk)
# the method get_object is used to get the object of the project with the given id,
#  if not found it will return 404 error
    # localhost/8000/route/1
    ## to retrieve a specific object from the model Project
    def get(self,request,pk):

        data = self.get_object(pk)
        serializer = ProjectSerializer(data)
        return Response(serializer.data,status=status.HTTP_200_OK)

