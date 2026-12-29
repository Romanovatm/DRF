from django.urls import path

from users.views import UserProfileAPIView, PaymentListAPIView

app_name = 'users'

urlpatterns = [
    path('profile/', UserProfileAPIView.as_view(), name='user_profile'),
    path('payments/', PaymentListAPIView.as_view(), name='payments_list'),
]
