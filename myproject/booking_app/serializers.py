from django.contrib.auth import authenticate

from .models import (Country, UserProfile, City, Service,Hotel,
                     HotelImage, Room, RoomImage,Booking, Review)

from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

class UserProfileRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'age',]
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class UserProfileLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name']


class CountryPofileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name', 'country_image']

class UserListProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'first_name', 'last_name', 'role', 'user_image']

class UserDetailProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class UserProfileReviewSerializer(serializers.ModelSerializer):
    country = CountryPofileSerializer()
    class Meta:
        model = UserProfile
        fields = ['first_name', 'user_image', 'country']

class CityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id', 'city_image', 'city_name']

class CityHotelSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields =['city_name']

class HotelImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelImage
        fields = ['hotel_image']

class HotelListSerializer(serializers.ModelSerializer):
    city = CityHotelSerializer()
    hotel_photos = HotelImageSerializer(many=True, read_only=True)
    class Meta:
        model = Hotel
        fields =['id', 'hotel_name', 'hotel_photos', 'city', 'hotel_stars', 'description']

class HotelCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = '__all__'


class CityDetailSerializer(serializers.ModelSerializer):
    cities = HotelListSerializer(many=True, read_only=True)
    class Meta:
        model = City
        fields = ['id', 'city_name', 'cities' ]

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['service_name','service_image']

class RoomListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ['id', 'room_number', 'room_type', 'room_status']

class RoomImageSerializer(serializers.ModelSerializer):
    class Meta:
        model =RoomImage
        fields = ['room_image']

class RoomDetailSerializer(serializers.ModelSerializer):
    room_photos = RoomImageSerializer(many=True, read_only=True)
    class Meta:
        model = Room
        fields = ['room_number', 'room_photos', 'price', 'room_type', 'room_status', 'description']

class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'

class ReviewCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'

class ReviewSerializer(serializers.ModelSerializer):
    user = UserProfileReviewSerializer()
    created_date = serializers.DateTimeField(format('%d-%m-%Y %H:%M'))
    class Meta:
        model = Review
        fields = ['user', 'text', 'created_date']

class HotelDetailSerializer(serializers.ModelSerializer):
    country_hotel = CountrySerializer()
    city = CityHotelSerializer()
    hotel_photos = HotelImageSerializer(many=True, read_only=True)
    service = ServiceSerializer(many=True)
    hotel_rooms = RoomListSerializer(many=True, read_only=True)
    hotel_reviews = ReviewSerializer(many=True, read_only=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_person = serializers.SerializerMethodField()

    class Meta:
        model = Hotel
        fields =['id', 'hotel_name','hotel_photos', 'country_hotel', 'city', 'street', 'postal_code', 'hotel_stars',
                 'description', 'service', 'description', 'hotel_rooms', 'get_avg_rating', 'get_count_person',
                 'hotel_reviews']

    def get_avg_rating(self, obj):
        obj.get_avg_rating()

    def get_count_person(self, obj):
        obj.get_count_person()
