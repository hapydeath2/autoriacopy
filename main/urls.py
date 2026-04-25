from django.urls import path, include
from . import views
from . import views_auth
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.car_list, name='home'),
    path('cars/', views.car_list, name='cars_list'),
    path('cars/<int:car_id>/', views.car_detail, name='car_detail'),
    
    # Authentication URLs
    path('login/', views.login_page, name='login'),
    path('register/', views.register_page, name='register'),
    path('profile/', views.profile_page, name='profile'),
    path('wishlist/', views.wishlist_redirect, name='wishlist_redirect'),
    path('login-redirect/', views.login_redirect, name='login_redirect'),
    path('register-redirect/', views.register_redirect, name='register_redirect'),
    path('logout/', views.logout_page, name='logout'),
    path('cars/create/', views.create_car, name='create_car'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),

    path('wishlist/toggle/<int:car_id>/', views.toggle_wishlist, name='toggle_wishlist'),
    path('wishlist/remove/<int:car_id>/', views.remove_from_wishlist, name='remove_from_wishlist'),
    path('api/user-wishlist/', views.user_wishlist_api, name='user_wishlist_api'),
    path('api/car/<int:car_id>/', views.car_detail_api, name='car_detail_api'),

    path('auth/google/', views_auth.google_login, name='google_login'),
    path('auth/google/callback/', views_auth.google_callback, name='google_callback'),
    path('test-google/', views_auth.test_google_view, name='test_google'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
