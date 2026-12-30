from django.urls import path
from .import views
urlpatterns = [
    path('login/', views.user_login,name='user_login'),
    path('logout/', views.user_logout,name='user_logout'),
    path('signup/', views.user_signup,name='user_signup'),
    path('list/',views.student_list,name='student_list'),
    path('add/', views.students_create, name='students_create'),
    path('edit/<int:id>/',views.student_update,name='student_update'),
    path('delete/<int:id>/',views.student_delete,name='student_delete'),
    path('profile/<int:id>/',views.student_profile, name='student_profile'),
    path('detail/<int:id>/' , views.student_detail, name='student_detail'),
]