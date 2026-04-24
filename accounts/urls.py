from django.urls import path
from .import views
from django.contrib.auth import views as auth_views
urlpatterns = [
    
    path('',views.home,name='dashboard'),
    
    path('register/',views.Register_user,name='register'),
    path('product/',views.product,name='products'),
    path('customer/<str:pk>',views.customer,name='customer'),
    path('createOrder/<str:pk>',views.createOrder,name='createOrder'),
    path('updateOrder/<str:pk>',views.updateOrder,name='updateOrder'),
    path('deletetOrder/<str:pk>',views.deleteOrder,name='deleteOrder'),
    path('login/',views.Login_user,name='login'),
    path('logout/',views.logOut,name='logout'),
    path('user/',views.userPage,name='user-page'), 
    path('account/',views.accountSettings,name='account'),
    path('rest_password/',auth_views.PasswordResetView.as_view(template_name='accounts/password_reset.html'),name='rest_password'), 
    path('reset_password_sent/',auth_views.PasswordResetDoneView.as_view(template_name='accounts/password_reset_sent.html'),name='reset_password_sent'),
    path('reset/<uidb64>/<token>/',auth_views.PasswordResetConfirmView.as_view(template_name='accounts/password_reset_successfully.html'),name='reset'),
    path('reset_password_complete/',auth_views.PasswordResetCompleteView.as_view(template_name='accounts/password_reset_complete.html'),name='reset_password_complete'),

    
    
]
