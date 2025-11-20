from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.contrib.auth.models import AbstractUser


class Country(models.Model):
    country_image = models.ImageField(upload_to='flags/')
    country_name = models.CharField(max_length=40, unique=True)

    def __str__(self):
       return self.country_name


class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(18),MaxValueValidator(80)],
                                           null=True,blank=True)

    user_image = models.ImageField(upload_to='user_photo/', null=True, blank=True)
    country = models.ForeignKey(Country, on_delete=models.CASCADE, null=True, blank=True)
    RoleChoices = (
    ('client', 'client'),
    ('owner', 'owner'))
    role = models.CharField(max_length=20, choices=RoleChoices, default='client')
    date_registered = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.first_name},{self.last_name}, {self.role}'

class City(models.Model):
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    city_name = models.CharField(max_length=30)
    city_image = models.ImageField(upload_to='city_images')

    def __str__(self):
        return f'{self.country}, {self.city_name}'

class Service(models.Model):
    service_image = models.ImageField(upload_to='service_photo')
    service_name = models.CharField(max_length=50)

    def __str__(self):
        return self.service_name

class Hotel(models.Model):
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='cities')
    hotel_name = models.CharField(max_length=60)
    country_hotel = models.ForeignKey(Country, on_delete=models.CASCADE)
    hotel_stars = models.PositiveSmallIntegerField(choices=[(i, str(i))for i in range(1,6)])
    street = models.CharField(max_length=100)
    postal_code = models.PositiveSmallIntegerField(verbose_name='почтовый индекс')
    description = models.TextField()
    service = models.ManyToManyField(Service)
    owner= models.ForeignKey(UserProfile, on_delete=models.CASCADE, null=True, blank=True)
    def __str__(self):
        return self.hotel_name

    def get_avg_rating(self):
        reviews = self.hotel_reviews.all()
        if reviews.exists():
           return round(sum([i.rating for i in reviews]) / reviews.count(), 1)
        return 0

    def get_count_person(self):
         return self.hotel_reviews.count()

class HotelImage(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='hotel_photos')
    hotel_image = models.ImageField(upload_to='hotel_images')

    def __str__(self):
        return f'{self.hotel}, {self.hotel_image}'

class Room(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='hotel_rooms')
    room_name = models.CharField(max_length=30)
    room_number = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    RoomTypeChoice = (
    ('Люкс', 'Люкс'),
    ('Семейный', 'Семейный'),
    ('Стандарт', 'Стандарт'),
    ('Двухместный', 'Двухместный'))
    room_type = models.CharField(max_length=30, choices=RoomTypeChoice)
    RoomStatusChoice = (
    ('занят', 'занят'),
    ('забронирован', 'забронирован'),
    ('свободен','свободен'))
    room_status = models.CharField(max_length=30, choices=RoomStatusChoice)
    description = models.TextField()

class RoomImage(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE,related_name='room_photos')
    room_image = models.ImageField(upload_to='room_image/')

    def __str__(self):
        return f'{self.room}'

class Booking(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user},{self.hotel}, {self.room}'

class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='reviews')
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='hotel_reviews')
    rating = models.PositiveIntegerField(choices=[(i, str(i)) for i in range(1, 11)])
    text = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user}, {self.rating}'