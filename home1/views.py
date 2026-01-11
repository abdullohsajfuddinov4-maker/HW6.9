from django.shortcuts import render
from rest_framework.generics import GenericAPIView
from .serializer import PhoneSerializer
from .models import Phone
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from rest_framework import status
#  Create your views here.

class ListCreateAPIView(GenericAPIView):
    serializer_class = PhoneSerializer
    queryset = Phone.objects.all()

    def get(self,request):
        serialize = self.get_serializer(self.get_queryset(),many=True)
        data = {
            "count":len(serialize.data),
            "data":serialize.data
        }
        return Response(data)

    def post(self,request):
        serialize = self.get_serializer(data= request.data)
        if serialize.is_valid():
            serialize.save()
            data = {
                "msh":"saqlandi",
                "data":serialize.data
            }
            return Response(data)

        data = {
            "msg":"hatilik"
        }
        return Response(data)


class DetailPhoneAPIView(GenericAPIView):
    serializer_class = PhoneSerializer
    queryset = Phone.objects.filter()

    def get_object(self,pk):
        try:
            return Phone.objects.get(pk=pk)
        except Phone.DoesNotExist:
            data = {
                "status":status.HTTP_204_NO_CONTENT,
                "msh":"hatolik"
            }
            return ValidationError(data)


    def get(self,request,pk):

        serialize = self.get_serializer(self.get_object(pk=pk))
        data = {
            "status":status.HTTP_200_OK,
            "data":serialize.data
        }
        return Response(data)

    def delete(self,request,pk):
        phone = self.get_object(pk=pk)
        if phone:
            phone.delete()
            data = {
                "msg":"delete"
            }
            return Response(data)

        data = {
            "msg":"error"
        }
        return Response(data)

    def put(self, request, pk):
        obj = self.get_object(pk)
        serializer = self.serializer_class(obj, data=request.data)

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            "msg": "update",
            "data": serializer.data
        })

    def patch(self,request,pk):
        phone = self.get_object(pk)
        if not phone:
            data = {
                "msg":"bulaqa phone yoq"
            }
            return Response(data)

        serializer = self.serializer_class(instance=phone,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            data = {
                "msg":"update",
                "data":serializer.data
            }
            return Response(data)
