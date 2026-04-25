#!/usr/bin/env python
import os
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from main.models import Car, User, Wishlist

# Create a test user if not exists
try:
    user = User.objects.get(email='test@example.com')
    print("Test user already exists")
except User.DoesNotExist:
    user = User.objects.create_user(
        username='testuser',
        email='test@example.com',
        password='testpass123'
    )
    print("Created test user")

# Create a test car if not exists
try:
    car = Car.objects.get(brand='Audi', model='A6')
    print("Test car already exists")
except Car.DoesNotExist:
    car = Car.objects.create(
        brand='Audi',
        model='A6',
        year=2022,
        price=45000,
        mileage=15000,
        fuel='Бензин',
        transmission='Автомат',
        image_url='https://res.cloudinary.com/dsypf2bkk/image/upload/v1775383495/audi_a6__628429177fx_dzjua1.webp',
        condition='used',
        transport_type='car',
        region='Киев',
        engine_volume=2.0,
        color='Черный',
        doors=4,
        seats=5,
        description='Отличный автомобиль в хорошем состоянии'
    )
    print("Created test car")

# Add car to wishlist
wishlist_item, created = Wishlist.objects.get_or_create(
    user=user,
    car=car
)
if created:
    print("Added car to wishlist")
else:
    print("Car already in wishlist")

print(f"User: {user.email}")
print(f"Car: {car.brand} {car.model}")
print(f"Wishlist items for user: {Wishlist.objects.filter(user=user).count()}")
