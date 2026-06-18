from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.RegisterView.as_view(), name='register'),
    path('profile/', views.ProfileView.as_view(), name='profile'),
    path('students/', views.StudentListView.as_view(), name='student-list'),
    path('lecturers/', views.LecturerListView.as_view(), name='lecturer-list'),
]
