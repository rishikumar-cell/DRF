from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from DRFapp.models import Students
from DRFapp.serializers import StudentSerializer

class TestView(APIView):
    def get(self, request, *args, **kwargs):
        '''data = {
            'username':'rishi',
            'years_active': 10
        }'''
        
        qs = Students.objects.all()
        student1 = qs.first() #getting first thing in data
        serializer = StudentSerializer(student1) #it gives only first thing in the data
        #serializer = StudentSerializer(qs, many=True) -->if we pass like this we get all the data in Student Object
        return Response(serializer.data)
    #create post method to recieve data like in a form

    def post(self,request,*args,**kwargs): #serializing the data from get function to post function
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors) 


