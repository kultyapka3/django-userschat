from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response

from agora_token_builder import RtmTokenBuilder
from json import load, loads
from random import randint
from time import time

from .models import Post
from .serializers import PostSerializer

with open('static/config.json', 'r') as f:
    config = load(f)

def get_token(request):
    app_id = config['APP_ID']
    app_certificate = config['APP_CERTIFICATE']
    channel_name = 'main'
    uid = str(randint(1, 230))
    role = 1
    expiration_time_in_seconds = 3600 * 24
    current_time_stamp = time()
    privilege_expired_ts = current_time_stamp + expiration_time_in_seconds

    token = RtmTokenBuilder.buildToken(app_id, app_certificate, uid, role, privilege_expired_ts)

    return JsonResponse({'token':token, 'uid':uid}, safe=False)

def login(request):
    return render(request, 'login.html')

def public_feed(request):
    posts = Post.objects.all().order_by('-created')
    context = {'posts': posts}

    return render(request, 'feed.html', context)

@api_view(['POST'])
def add_post(request):
    data = request.data

    post = Post.objects.create(
        sender=data['sender'],
        body=data['body']
    )

    serializer = PostSerializer(post, many=False)

    return Response(serializer.data)
