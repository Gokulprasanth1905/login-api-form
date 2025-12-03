from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import User, PlaceDetail
from .serializers import UserSerializer, PlaceDetailSerializer
import hashlib
from django.shortcuts import render, redirect
import time


class RegisterAPI(APIView):

    def post(self, request):
        data = request.data

        # 1. Username exists check
        username = data.get("username")
        if User.objects.filter(username=username).exists():
            return Response(
                {"status": False, "msg": "Username already exists"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # 2. Password Strength Check
        password = data.get("password")
        if not password:
            return Response({"status": False, "msg": "Password is required"},
                            status=status.HTTP_400_BAD_REQUEST)

        if len(password) < 8:
            return Response({"status": False, "msg": "Password must be at least 8 characters long"},
                            status=status.HTTP_400_BAD_REQUEST)

        if not any(c.isupper() for c in password):
            return Response({"status": False, "msg": "Password must contain at least 1 uppercase letter"},
                            status=status.HTTP_400_BAD_REQUEST)

        if not any(c.islower() for c in password):
            return Response({"status": False, "msg": "Password must contain at least 1 lowercase letter"},
                            status=status.HTTP_400_BAD_REQUEST)

        if not any(c.isdigit() for c in password):
            return Response({"status": False, "msg": "Password must contain at least 1 number"},
                            status=status.HTTP_400_BAD_REQUEST)

        if not any(not c.isalnum() for c in password):
            return Response({"status": False, "msg": "Password must contain at least 1 special character"},
                            status=status.HTTP_400_BAD_REQUEST)

        # 3. Encrypt password
        data["password"] = hashlib.sha256(password.encode()).hexdigest()

        # 4. Serialize & save
        serializer = UserSerializer(data=data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {"status": True, "msg": "User Registered Successfully"},
                status=status.HTTP_201_CREATED
            )

        return Response(
            {"status": False, "errors": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST
        )


class LoginAPI(APIView):

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        if not username or not password:
            return Response({"status": False, "msg": "Username & Password required"})

        encrypted = hashlib.sha256(password.encode()).hexdigest()

        try:
            user = User.objects.get(username=username, password=encrypted)

            # 🔥 SET SESSION HERE
            request.session["username"] = user.username
            request.session["user_id"] = user.id

            return Response(
                {"status": True, "name": user.first_name},
                status=status.HTTP_200_OK
            )

        except User.DoesNotExist:
            return Response({"status": False, "msg": "Invalid Username or Password"})



class ResetPasswordAPI(APIView):

    def post(self, request):
        user_input = request.data.get("user_input")
        new_password = request.data.get("new_password")

        if not user_input or not new_password:
            return Response({"status": False, "msg": "All fields are required"})

        # Find by username OR email
        try:
            user = User.objects.get(username=user_input)
        except User.DoesNotExist:
            try:
                user = User.objects.get(email=user_input)
            except:
                return Response({"status": False, "msg": "User not found"})

        # Update password
        encrypted = hashlib.sha256(new_password.encode()).hexdigest()
        user.password = encrypted
        user.save()

        return Response({"status": True, "msg": "Password updated successfully"})



def login_page(request):
    timestamp = str(int(time.time()))
    return render(request, "login.html", {"cache_bust": timestamp})

def register_page(request):
    timestamp = str(int(time.time()))
    return render(request, "register.html" , {"cache_bust": timestamp})

def home_page(request):
    timestamp = str(int(time.time()))
    return render(request, "home.html", {"cache_bust": timestamp})


class PlaceDetailAPI(APIView):

    def get_object(self, pk):
        try:
            return PlaceDetail.objects.get(id=pk)
        except PlaceDetail.DoesNotExist:
            return None

    # GET single place
    def get(self, request, pk=None):
        if pk is None:
            # Return all places
            qs = PlaceDetail.objects.all().order_by("id")
            serializer = PlaceDetailSerializer(qs, many=True)
            return Response({"status": True, "data": serializer.data})

        obj = PlaceDetail.objects.get(id=pk)
        if not obj:
            return Response({"status": False, "msg": "Not found"})

        serializer = PlaceDetailSerializer(obj)
        return Response({"status": True, "data": serializer.data})

    # POST create
    def post(self, request):
        serializer = PlaceDetailSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"status": True, "msg": "Place Added Successfully"})
        return Response({"status": False, "errors": serializer.errors})

    # PUT update
    def put(self, request, pk):
        obj = self.get_object(pk)
        if not obj:
            return Response({"status": False, "msg": "Not found"})

        serializer = PlaceDetailSerializer(obj, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"status": True, "msg": "Updated", "data": serializer.data})
        return Response({"status": False, "errors": serializer.errors})

    # DELETE delete
    def delete(self, request, pk):
        obj = self.get_object(pk)
        if not obj:
            return Response({"status": False, "msg": "Not found"})
        obj.delete()
        return Response({"status": True, "msg": "Deleted"})


def logout_page(request):
    request.session.flush()
    return redirect('/login/')
