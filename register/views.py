from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import IsAuthenticated

# Create your views here.

@api_view(['POST'])
def signup(request):
    username = request.data.username
    password = request.data.password

    if not username or not password:
        return Response(
            {'error':'Missing Fields Username or Password'},
            status = 400
        )

    if User.objects.filter(username=username).exists():
        return Response(
            {'error':'Username Already Exists'},
            status = 409
        )
    user = User.objects.create_user(username=username, password=password)

    token = RefreshToken.for_user(user)

    return Response(
        {
            'access_token':token.access_token,
            'refresh_token':token
        }
    )


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_user(request):
    user = request.user
    return Response(
        {
            'id':user.id,
            'username':user.username
        }
    )

