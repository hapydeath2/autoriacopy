from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect
from main.models import Car
from django.contrib.auth import logout
from main.forms import CarForm
from django.contrib.auth.decorators import login_required


# ============= CAR VIEWS =============

def home(request):
    filtered_cars = Car.objects.all()

    brand = request.GET.get('brand')
    max_price = request.GET.get('max_price')
    min_price = request.GET.get('min_price')
    min_year = request.GET.get('min_year')
    max_year = request.GET.get('max_year')
    fuel_type = request.GET.get('fuel')
    transmission_type = request.GET.get('transmission')
    transport_type = request.GET.get('transport_type')
    region = request.GET.get('region')
    max_mileage = request.GET.get('max_mileage')
    condition = request.GET.get('condition')
    sort = request.GET.get('sort')

    year_from = request.GET.get('year_from')
    year_to = request.GET.get('year_to')

    price_from = request.GET.get('price_from')
    price_to = request.GET.get('price_to')

    if brand:
        filtered_cars = filtered_cars.filter(brand__icontains=brand)

    if max_price:
        try:
            max_price_val = int(max_price)
            if max_price_val > 0:
                filtered_cars = filtered_cars.filter(price__lte=max_price_val)
        except ValueError:
            pass

    if min_price:
        try:
            min_price_val = int(min_price)
            if min_price_val > 0:
                filtered_cars = filtered_cars.filter(price__gte=min_price_val)
        except ValueError:
            pass

    if price_from:
        try:
            price_from_val = int(price_from)
            if price_from_val > 0:
                filtered_cars = filtered_cars.filter(price__gte=price_from_val)
        except ValueError:
            pass

    if price_to:
        try:
            price_to_val = int(price_to)
            if price_to_val > 0:
                filtered_cars = filtered_cars.filter(price__lte=price_to_val)
        except ValueError:
            pass

    if min_year:
        try:
            min_year_val = int(min_year)
            if min_year_val > 1900:  # Reasonable minimum year
                filtered_cars = filtered_cars.filter(year__gte=min_year_val)
        except ValueError:
            pass

    if max_year:
        try:
            max_year_val = int(max_year)
            if max_year_val > 1900 and max_year_val <= 2030:
                filtered_cars = filtered_cars.filter(year__lte=max_year_val)
        except ValueError:
            pass

    if year_from:
        try:
            year_from_val = int(year_from)
            if year_from_val > 1900:
                filtered_cars = filtered_cars.filter(year__gte=year_from_val)
        except ValueError:
            pass

    if year_to:
        try:
            year_to_val = int(year_to)
            if year_to_val > 1900 and year_to_val <= 2030:
                filtered_cars = filtered_cars.filter(year__lte=year_to_val)
        except ValueError:
            pass

    if fuel_type:
        filtered_cars = filtered_cars.filter(fuel__icontains=fuel_type)

    if transmission_type:
        filtered_cars = filtered_cars.filter(transmission__icontains=transmission_type)

    if transport_type:
        filtered_cars = filtered_cars.filter(transport_type=transport_type)

    if region:
        filtered_cars = filtered_cars.filter(region__icontains=region)

    if max_mileage:
        try:
            max_mileage_val = int(max_mileage)
            if max_mileage_val > 0:
                filtered_cars = filtered_cars.filter(mileage__lte=max_mileage_val)
        except ValueError:
            pass

    if condition:
        filtered_cars = filtered_cars.filter(condition=condition)

    if sort == 'price_asc':
        filtered_cars = filtered_cars.order_by('price')
    elif sort == 'price_desc':
        filtered_cars = filtered_cars.order_by('-price')
    elif sort == 'id_asc':
        filtered_cars = filtered_cars.order_by('id')
    elif sort == 'id_desc':
        filtered_cars = filtered_cars.order_by('-id')
    else:
        filtered_cars = filtered_cars.order_by('id')

    return render(request, 'main/car_list.html', {'cars': filtered_cars})


def car_list(request):
    filtered_cars = Car.objects.all()

    brand = request.GET.get('brand')
    max_price = request.GET.get('max_price')
    min_price = request.GET.get('min_price')
    min_year = request.GET.get('min_year')
    max_year = request.GET.get('max_year')
    fuel_type = request.GET.get('fuel')
    transmission_type = request.GET.get('transmission')
    transport_type = request.GET.get('transport_type')
    region = request.GET.get('region')
    max_mileage = request.GET.get('max_mileage')
    condition = request.GET.get('condition')
    sort = request.GET.get('sort')

    year_from = request.GET.get('year_from')
    year_to = request.GET.get('year_to')

    price_from = request.GET.get('price_from')
    price_to = request.GET.get('price_to')

    if brand:
        filtered_cars = filtered_cars.filter(brand__icontains=brand)

    if max_price:
        try:
            max_price_val = int(max_price)
            if max_price_val > 0:
                filtered_cars = filtered_cars.filter(price__lte=max_price_val)
        except ValueError:
            pass

    if min_price:
        try:
            min_price_val = int(min_price)
            if min_price_val > 0:
                filtered_cars = filtered_cars.filter(price__gte=min_price_val)
        except ValueError:
            pass

    if price_from:
        try:
            price_from_val = int(price_from)
            if price_from_val > 0:
                filtered_cars = filtered_cars.filter(price__gte=price_from_val)
        except ValueError:
            pass

    if price_to:
        try:
            price_to_val = int(price_to)
            if price_to_val > 0:
                filtered_cars = filtered_cars.filter(price__lte=price_to_val)
        except ValueError:
            pass

    if min_year:
        try:
            min_year_val = int(min_year)
            if min_year_val > 1900:  # Reasonable minimum year
                filtered_cars = filtered_cars.filter(year__gte=min_year_val)
        except ValueError:
            pass

    if max_year:
        try:
            max_year_val = int(max_year)
            if max_year_val > 1900 and max_year_val <= 2030:  # Reasonable year range
                filtered_cars = filtered_cars.filter(year__lte=max_year_val)
        except ValueError:
            pass

    if year_from:
        try:
            year_from_val = int(year_from)
            if year_from_val > 1900:
                filtered_cars = filtered_cars.filter(year__gte=year_from_val)
        except ValueError:
            pass

    if year_to:
        try:
            year_to_val = int(year_to)
            if year_to_val > 1900 and year_to_val <= 2030:
                filtered_cars = filtered_cars.filter(year__lte=year_to_val)
        except ValueError:
            pass

    if fuel_type:
        filtered_cars = filtered_cars.filter(fuel__icontains=fuel_type)

    if transmission_type:
        filtered_cars = filtered_cars.filter(transmission__icontains=transmission_type)

    if transport_type:
        filtered_cars = filtered_cars.filter(transport_type=transport_type)

    if region:
        filtered_cars = filtered_cars.filter(region__icontains=region)

    if max_mileage:
        try:
            max_mileage_val = int(max_mileage)
            if max_mileage_val > 0:
                filtered_cars = filtered_cars.filter(mileage__lte=max_mileage_val)
        except ValueError:
            pass

    if condition:
        filtered_cars = filtered_cars.filter(condition=condition)

    if sort == 'price_asc':
        filtered_cars = filtered_cars.order_by('price')
    elif sort == 'price_desc':
        filtered_cars = filtered_cars.order_by('-price')
    elif sort == 'id_asc':
        filtered_cars = filtered_cars.order_by('id')
    elif sort == 'id_desc':
        filtered_cars = filtered_cars.order_by('-id')
    else:
        filtered_cars = filtered_cars.order_by('id')

    return render(request, 'main/car_list.html', {'cars': filtered_cars})


def car_detail(request, car_id):
    try:
        car = Car.objects.get(id=car_id)
    except Car.DoesNotExist:
        return HttpResponse('Автомобиль не найден')

    return render(request, 'main/car_detail.html', {'car': car})


# ============= AUTH VIEWS =============

from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from main.models import User, UserProfile, Wishlist
from main.forms import CustomUserCreationForm, CustomAuthenticationForm


def login_page(request):
    if request.method == 'POST':
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            if user is not None:
                login(request, user)
                return redirect('profile')
            else:
                messages.error(request, 'Неверный email или пароль')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме')
    else:
        form = CustomAuthenticationForm()
    return render(request, 'main/auth/login.html', {'form': form})


def register_page(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.create(user=user)
            login(request, user)
            return redirect('profile')
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме')
    else:
        form = CustomUserCreationForm()
    return render(request, 'main/auth/register.html', {'form': form})


def profile_page(request):
    if not request.user.is_authenticated:
        return redirect('login')

    wishlist_items = Wishlist.objects.filter(user=request.user).select_related('car')

    return render(request, 'main/auth/profile.html', {
        'wishlist_items': wishlist_items
    })


from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

@require_POST
@csrf_exempt
def toggle_wishlist(request, car_id):
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)
    
    try:
        car = Car.objects.get(id=car_id)
        wishlist_item, created = Wishlist.objects.get_or_create(
            user=request.user,
            car=car
        )
        
        if not created:
            wishlist_item.delete()
            return JsonResponse({'status': 'removed'})
        else:
            return JsonResponse({'status': 'added'})
            
    except Car.DoesNotExist:
        return JsonResponse({'error': 'Car not found'}, status=404)


@require_POST
@csrf_exempt
def remove_from_wishlist(request, car_id):
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)
    
    try:
        car = Car.objects.get(id=car_id)
        wishlist_item = Wishlist.objects.get(user=request.user, car=car)
        wishlist_item.delete()
        return JsonResponse({'status': 'removed'})
        
    except (Car.DoesNotExist, Wishlist.DoesNotExist):
        return JsonResponse({'error': 'Item not found'}, status=404)


def user_wishlist_api(request):
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)
    
    wishlist_items = Wishlist.objects.filter(user=request.user).values_list('car__id', flat=True)
    return JsonResponse({'wishlist': list(wishlist_items)})


def car_detail_api(request, car_id):
    try:
        car = Car.objects.get(id=car_id)
        return JsonResponse({
            'id': car.id,
            'brand': car.brand,
            'model': car.model,
            'year': car.year,
            'price': car.price,
            'mileage': car.mileage,
            'fuel': car.fuel,
            'transmission': car.transmission,
            'image_url': car.image_url,
            'condition': car.condition,
            'transport_type': car.transport_type,
            'region': car.region,
            'engine_volume': car.engine_volume,
            'color': car.color,
            'doors': car.doors,
            'seats': car.seats,
            'description': car.description,
            'is_active': car.is_active,
            'created_at': car.created_at.isoformat(),
            'updated_at': car.updated_at.isoformat()
        })
    except Car.DoesNotExist:
        return JsonResponse({'error': 'Car not found'}, status=404)


def logout_page(request):
    logout(request)
    return redirect('home')

def wishlist_redirect(request):
    return render(request, 'main/wishlist.html')

def login_redirect(request):
    return render(request, 'main/login_redirect.html')

def register_redirect(request):
    return render(request, 'main/register_redirect.html')


@login_required
def create_car(request):
    if request.user.role not in ['buyer', 'admin']:
        return HttpResponse('У вас нет прав для добавления автомобилей', status=403)
    
    if request.method == 'POST':
        form = CarForm(request.POST)
        if form.is_valid():
            car = form.save()
            return redirect('car_detail', car_id=car.id)
    else:
        form = CarForm()
    
    return render(request, 'main/create_car.html', {'form': form})


@login_required
def edit_profile(request):
    if request.method == 'POST':
        if 'avatar' in request.FILES:
            request.user.avatar = request.FILES['avatar']
            request.user.save()
            return JsonResponse({'success': True, 'message': 'Аватарка успешно загружена'})

        first_name = request.POST.get('first_name')
        phone = request.POST.get('phone')
        
        if first_name:
            request.user.first_name = first_name
        if phone:
            request.user.phone = phone
            
        request.user.save()
        return redirect('profile')
    
    return render(request, 'main/edit_profile.html')


def get_avatar_url(user):
    if user.avatar:
        return user.avatar.url
    elif user.google_avatar:
        return user.google_avatar
    else:
        return 'https://res.cloudinary.com/dsypf2bkk/image/upload/v1776700316/og-placeholder_udfz1u.png'
