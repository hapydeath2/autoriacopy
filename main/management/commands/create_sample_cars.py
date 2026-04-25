from django.core.management.base import BaseCommand
from django.db import transaction
from main.models import Car, CarImage
import random

class Command(BaseCommand):
    help = 'Create sample car data with complete information'

    def handle(self, *args, **options):
        with transaction.atomic():
            # Create cars without clearing to avoid table dependency issues
            
            sample_cars = [
                {
                    'brand': 'Audi',
                    'model': 'A6',
                    'year': 2022,
                    'price': 45000,
                    'mileage': 15000,
                    'fuel': 'Бензин',
                    'transmission': 'Автомат',
                    'image_url': 'https://res.cloudinary.com/dsypf2bkk/image/upload/v1775383495/audi_a6__628429177fx_dzjua1.webp',
                    'condition': 'used',
                    'transport_type': 'car',
                    'region': 'Киев',
                    'engine_volume': 2.0,
                    'color': 'Черный',
                    'doors': 4,
                    'seats': 5,
                    'description': 'Отличное состояние, полный комплект, один владелец',
                    'is_active': True,
                },
                {
                    'brand': 'BMW',
                    'model': 'X5',
                    'year': 2021,
                    'price': 62000,
                    'mileage': 25000,
                    'fuel': 'Дизель',
                    'transmission': 'Автомат',
                    'image_url': 'https://res.cloudinary.com/dsypf2bkk/image/upload/v1775383495/bmw_x5_sample.jpg',
                    'condition': 'used',
                    'transport_type': 'car',
                    'region': 'Харьков',
                    'engine_volume': 3.0,
                    'color': 'Белый',
                    'doors': 5,
                    'seats': 7,
                    'description': 'Премиальная комплектация M Sport, кожаный салон',
                    'is_active': True,
                },
                {
                    'brand': 'Mercedes-Benz',
                    'model': 'E-Class',
                    'year': 2023,
                    'price': 78000,
                    'mileage': 8000,
                    'fuel': 'Бензин',
                    'transmission': 'Автомат',
                    'image_url': 'https://res.cloudinary.com/dsypf2bkk/image/upload/v1775383495/mercedes_eclass_sample.jpg',
                    'condition': 'new',
                    'transport_type': 'car',
                    'region': 'Одесса',
                    'engine_volume': 2.5,
                    'color': 'Серебристый',
                    'doors': 4,
                    'seats': 5,
                    'description': 'Новый автомобиль, гарантия от дилера',
                    'is_active': True,
                },
                {
                    'brand': 'Toyota',
                    'model': 'Camry',
                    'year': 2020,
                    'price': 35000,
                    'mileage': 45000,
                    'fuel': 'Бензин',
                    'transmission': 'Автомат',
                    'image_url': 'https://res.cloudinary.com/dsypf2bkk/image/upload/v1775383495/toyota_camry_sample.jpg',
                    'condition': 'used',
                    'transport_type': 'car',
                    'region': 'Львов',
                    'engine_volume': 2.5,
                    'color': 'Синий',
                    'doors': 4,
                    'seats': 5,
                    'description': 'Хорошее техническое состояние, обслуживался у официального дилера',
                    'is_active': True,
                },
                {
                    'brand': 'Volkswagen',
                    'model': 'Tiguan',
                    'year': 2022,
                    'price': 41000,
                    'mileage': 20000,
                    'fuel': 'Бензин',
                    'transmission': 'Робот',
                    'image_url': 'https://res.cloudinary.com/dsypf2bkk/image/upload/v1775383495/vw_tiguan_sample.jpg',
                    'condition': 'used',
                    'transport_type': 'car',
                    'region': 'Днепр',
                    'engine_volume': 2.0,
                    'color': 'Коричневый',
                    'doors': 5,
                    'seats': 5,
                    'description': 'Комплектация Highline, панорамная крыша',
                    'is_active': True,
                },
            ]

            for car_data in sample_cars:
                car = Car.objects.create(**car_data)
                
                # Add sample images for each car
                for i in range(1, 4):  # Add 3 images per car
                    CarImage.objects.create(
                        car=car,
                        image=f'https://res.cloudinary.com/dsypf2bkk/image/upload/car_{car.id}_image_{i}.jpg',
                        is_main=(i == 1)
                    )

        self.stdout.write(
            self.style.SUCCESS('Successfully created sample car data')
        )
