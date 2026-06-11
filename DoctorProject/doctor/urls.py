from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('', views.home, name='home'),
    path('profile/', views.profile, name='profile'),
    path('contact/', views.contact, name='contact'),
    path('doctor_list/', views.doctor_list, name='doctor_list'),
    path('doctor/insert/',views.insert_doctor,name='insert_doctor'),
    path('doctor_edit/<int:id>/', views.doctor_edit, name='doctor_edit'),
    path('doctor_update/<int:id>/', views.doctor_update, name='doctor_update'),
    path('doctor_delete/<int:id>/', views.doctor_delete, name='doctor_delete'),
    path('doctor/<int:doctor_id>/pay/', views.payment_checkout, name='payment_checkout'),
    path('payment/success/', views.payment_success, name='payment_success'),
    path('payment/history/', views.payment_history, name='payment_history'),
]