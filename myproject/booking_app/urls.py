from .views import(UserProfileListAPIView,UserProfileDetailAPIView,HotelListView,HotelDetailView,

                   CityListView,CityDetailView,RoomListViewSet,RoomDetailView,BookingViewSet,
                   ReviewCreateAPIView,ReviewEditAPIView,HotelViewSet,RegisterView,LoginView,LogoutView)

from rest_framework import routers
from django.urls import path,include

router = routers.DefaultRouter()
router.register(r'booking', BookingViewSet)
router.register('hotel_create', HotelViewSet)


urlpatterns =[
    path('', include(router.urls)),
    path('hotel/',HotelListView.as_view(), name='hotel_list'),
    path('hotel/<int:pk>/', HotelDetailView.as_view(), name='hotel_detail'),
    path('city/', CityListView.as_view(), name='city_list'),
    path('city/<int:pk>/', CityDetailView.as_view(), name='city_detail'),
    path('rooms/', RoomListViewSet.as_view(), name='room_list'),
    path('rooms/<int:pk>/', RoomDetailView.as_view(), name='room_detail'),
    path('user/',UserProfileListAPIView.as_view(), name='user_list'),
    path('user/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user_detail'),
    path('reviews/', ReviewCreateAPIView.as_view(), name='create_review'),
    path('reviews/<int:pk>/', ReviewEditAPIView.as_view(), name='edit_detail'),
    path('register/', RegisterView.as_view(), name='register_list'),
    path('login/', LoginView.as_view(), name='login_list'),
    path('logout/', LogoutView.as_view(), name='logout_list'),
]