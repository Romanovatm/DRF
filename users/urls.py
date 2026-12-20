from django.urls import path

from users.views import UserUpdateAPIView

app_name = 'users'

urlpatterns = [
    path('/<int:pk>/update/', UserUpdateAPIView.as_view(), name='users_update'),
]
