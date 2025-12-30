from django.shortcuts import render,get_object_or_404
# from django.http import JsonResponse #This is used for returning the json response.

from .models import Student,Employee,Blog,Comment
from .serializers import StudentSerializer,EmployeeSerializer,BlogSerializer,CommentSerializer
from rest_framework.response import Response
import rest_framework
from rest_framework.decorators import api_view
from rest_framework import status

from rest_framework.views import APIView
from django.http import Http404
from rest_framework import mixins,generics,viewsets

from .pagination import CustomPagination

from .filters import EmployeeFilter

from rest_framework.filters import SearchFilter,OrderingFilter

# Create your views here.




#This is the manual method.
# def studentsView(request):
#     students=Student.objects.all()
#     student_list=list(students.values())
#     return JsonResponse(student_list,safe=False) #we have to add the safe=False compulsorily because without this there comes a error.






#This is the function based views.
@api_view(['GET','POST']) #decorators
def StudentView(request):
    if request.method=="GET":
        #GET ALL THE DATA FROM THE STUDENTS TABLE.
        students=Student.objects.all()
        serializer=StudentSerializer(students,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    elif request.method=="POST":
        serializer=StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    print(serializer.error)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','PUT','DELETE'])
def StudentDetailView(request,pk):
    try:
        student=Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    if request.method=="GET":
        serializer=StudentSerializer(student)
        return Response(serializer.data,status=status.HTTP_200_OK)
    elif request.method=="PUT":
        serializer=StudentSerializer(student,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        
    elif request.method=="DELETE":
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
    


"""   
#It is from a class based view.It reuse the code and it is recommended form of coding the logic.
class Employee_View(APIView):
    def get(self,request):
        employees=Employee.objects.all()
        serializer=EmployeeSerializer(employees,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    
    def post(self,request):
        serializer=EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        
    
class EmployeeDetail(APIView):
    def get_object(self,pk):
        try:
            return Employee.objects.get(pk=pk)
        except Employee.DoesNotExist:
            raise Http404
        
    def get(self,request,pk):
        employee=self.get_object(pk)
        serializer=EmployeeSerializer(employee)
        return Response(serializer.data,status=status.HTTP_200_OK)
    
    def put(self,request,pk):
        employee=self.get_object(pk)
        serializer=EmployeeSerializer(employee,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self,request,pk):
        employee=self.get_object(pk)
        employee.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
"""






""" 
Mixins.



Mixins are reusable code classes in object oriented programming that provide a specific functionalities.

In django_rest_framework,mixins are used to add common functionality to view.
   Create
   Read
   Update
   Delete
   
There are bulit in mixins and they are:

    ListModelMixins----It helps to list all the data inside the model.   (list())
    CreateModelMixins---It helps to create the new data.   (create())
    RetriewModelMixins----It helps to see the individual data i.e detail view.  (retrieve())
    UpdateModelMixins---It helps to edit the existing data.  (update())
    DestroyModelMixins---It helps to delete the existing data.  (destroy())


class Employee_View(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer
    
    def get(self,request):
        return self.list(request)
    
    def post(self,request):
        return self.create(request)
    
    
class EmployeeDetail(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer
    
    def get(self,request,pk):
        return self.retrieve(request,pk)
    
    def put(self,request,pk):
        return self.update(request,pk)
    
    def delete(self,request,pk):
        return self.destroy(request,pk)  
    
"""






"""
Generics.

1.ListAPIView.-----For listing the objects.
2.CreateAPIView.----For creating the objects.
3.RetrieveAPIView.----For retriving a single object using a pk.
4.UpdateAPIView.-----For Updating a single object using a pk.
5.DestroyAPIView.----For deleting a single object using a pk.



class Employee_View(generics.ListCreateAPIView):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer

class EmployeeDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer
    lookup_field='pk'
    
"""








"""

Viewsets.
                      list()
viewsets.ViewSet------create()
                       retreive()
                       update()
                       delete()



class EmployeeViewSet(viewsets.ViewSet):
    def list(self,request):
        queryset=Employee.objects.all()
        serializer=EmployeeSerializer(queryset,many=True)
        return Response(serializer.data)
    
    def create(self,request):
        serializer=EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors)
    
    def retrieve(self,request,pk=None):
        employee=get_object_or_404(Employee,pk=pk)
        serializer=EmployeeSerializer(employee)
        return Response(serializer.data,status=status.HTTP_200_OK)
    
    def update(self,request,pk=None):
        employee=get_object_or_404(Employee,pk=pk)
        serializer=EmployeeSerializer(employee,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    
    def delete(self,request,pk=None):
        employee=get_object_or_404(Employee,pk=pk)
        employee.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
        
        
"""







#ModelViewSets.
#It make all the things required for CRUD operations in a single class.
class EmployeeViewSet(viewsets.ModelViewSet):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer
    pagination_class=CustomPagination
    filterset_class=EmployeeFilter
    
class BlogView(generics.ListCreateAPIView):
    queryset=Blog.objects.all()
    serializer_class=BlogSerializer
    filter_backends=[SearchFilter,OrderingFilter]
    search_fields=['^blog_title','blog_name']#^ means startswith,==means exact,=@ means contains.
    ordering_fields=['id']
    
class CommentView(generics.ListCreateAPIView):
    queryset=Comment.objects.all()
    serializer_class=CommentSerializer

class BlogDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset=Blog.objects.all()
    serializer_class=BlogSerializer
    lookup_fields='pk'

class CommentDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset=Comment.objects.all()
    serializer_class=CommentSerializer
    lookup_fields='pk'

