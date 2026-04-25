import os
from django.shortcuts import redirect, render
from django.contrib.auth import login
from django.conf import settings
from django.http import HttpResponse
from google_auth_oauthlib.flow import Flow
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from main.models import User
import json

# Разрешаем HTTP для разработки
os.environ['OAUTHLIB_INSECURE_TRANSPORT'] = '1'

def google_login(request):
    try:
        flow = Flow.from_client_config(
            {'web': {
                'client_id': settings.GOOGLE_OAUTH2_CLIENT_ID,
                'client_secret': settings.GOOGLE_OAUTH2_CLIENT_SECRET,
                'auth_uri': 'https://accounts.google.com/o/oauth2/auth',
                'token_uri': 'https://oauth2.googleapis.com/token',
            }},
            redirect_uri=settings.GOOGLE_REDIRECT_URI,
            scopes=['openid', 'https://www.googleapis.com/auth/userinfo.profile', 'https://www.googleapis.com/auth/userinfo.email']
        )
        
        authorization_url, state = flow.authorization_url()
        request.session['oauth_state'] = state
        
        return redirect(authorization_url)
        
    except Exception as e:
        return redirect('login')

def google_callback(request):
    print("=== DEBUG: google_callback called ===")
    print(f"DEBUG: request.GET = {request.GET}")
    
    try:
        flow = Flow.from_client_config(
            {'web': {
                'client_id': settings.GOOGLE_OAUTH2_CLIENT_ID,
                'client_secret': settings.GOOGLE_OAUTH2_CLIENT_SECRET,
                'auth_uri': 'https://accounts.google.com/o/oauth2/auth',
                'token_uri': 'https://oauth2.googleapis.com/token',
            }},
            redirect_uri=settings.GOOGLE_REDIRECT_URI,
            scopes=['openid', 'https://www.googleapis.com/auth/userinfo.profile', 'https://www.googleapis.com/auth/userinfo.email']
        )
        
        print("DEBUG: Flow created successfully")
        flow.fetch_token(authorization_response=request.build_absolute_uri())
        print("DEBUG: Token fetched successfully")
        
        if not flow.credentials:
            print("DEBUG: No credentials in flow")
            return redirect('login')
        
        credentials = flow.credentials
        print("DEBUG: Got credentials successfully")

        request_session = Request()
        try:
            user_info_service = build('oauth2', 'v2', credentials=credentials)
            user_info = user_info_service.userinfo().get().execute()
            print(f"DEBUG: User info retrieved: {user_info}")
        except Exception as e:
            print(f"DEBUG: Error getting user info: {e}")
            return redirect('login')
        
        email = user_info.get('email', '')
        name = user_info.get('name', '')
        google_id = user_info.get('id', '')
        picture_url = user_info.get('picture', '')
        
        if not email:
            return redirect('login')

        user, created = User.objects.get_or_create(
            email=email,
            defaults={
                'username': email.split('@')[0],
                'first_name': name,
                'google_id': google_id,
                'google_avatar': picture_url,
                'is_verified': True
            }
        )

        if not created and not user.google_avatar and picture_url:
            user.google_avatar = picture_url
            user.save()

        login(request, user)
        
        return redirect('profile')
        
    except Exception as e:
        return redirect('login')


def test_google_view(request):
    return HttpResponse("Google OAuth URL работает!")
