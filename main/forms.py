from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import authenticate
from main.models import User, Car


class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True, label='Email')
    first_name = forms.CharField(max_length=30, required=False, label='Имя')
    phone = forms.CharField(max_length=20, required=False, label='Телефон')

    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'phone', 'password1', 'password2')
        labels = {
            'username': 'Логин',
            'password1': 'Пароль',
            'password2': 'Подтверждение пароля',
        }

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.phone = self.cleaned_data['phone']
        if commit:
            user.save()
        return user


class CustomAuthenticationForm(AuthenticationForm):
    username = forms.CharField(label='Логин или почта', widget=forms.TextInput(attrs={'autofocus': True}))
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = 'Логин или почта'
        self.fields['password'].label = 'Пароль'
    
    def clean(self):
        username_or_email = self.cleaned_data.get('username')
        password = self.cleaned_data.get('password')
        
        print(f"DEBUG: Login attempt - username_or_email: {username_or_email}")
        
        if username_or_email and password:
            try:
                user = User.objects.get(email=username_or_email)
                username = user.username
                print(f"DEBUG: Found user by email: {username}")
            except User.DoesNotExist:
                username = username_or_email
                print(f"DEBUG: Using username directly: {username}")

            self.user_cache = authenticate(self.request, username=username, password=password)
            print(f"DEBUG: Authentication result: {self.user_cache}")
            
            if self.user_cache is None:
                print(f"DEBUG: Authentication failed for username: {username}")
                raise forms.ValidationError('Неверный логин, почта или пароль')
            else:
                print(f"DEBUG: Authentication successful for user: {self.user_cache}")
                self.confirm_login_allowed(self.user_cache)
        
        return self.cleaned_data


class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = [
            'brand', 'model', 'year', 'price', 'mileage', 'fuel', 
            'transmission', 'image_url', 'condition', 'transport_type',
            'region', 'engine_volume', 'color', 'doors', 'seats', 'description'
        ]
        labels = {
            'brand': 'Марка',
            'model': 'Модель',
            'year': 'Год выпуска',
            'price': 'Цена ($)',
            'mileage': 'Пробег (км)',
            'fuel': 'Топливо',
            'transmission': 'Коробка передач',
            'image_url': 'URL изображения',
            'condition': 'Состояние',
            'transport_type': 'Тип транспорта',
            'region': 'Регион',
            'engine_volume': 'Объем двигателя (л)',
            'color': 'Цвет',
            'doors': 'Количество дверей',
            'seats': 'Количество мест',
            'description': 'Описание'
        }
