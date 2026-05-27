from django.urls import path
from . import views
urlpatterns = [
    path('',views.home, name='home'),
    path('search/',views.search, name='search'),
    path('Dashboard/',views.Dashboard, name='Dashboard'),
    path('view_record<int:id>',views.view_record, name='view_record'),
    path('update_record<int:id>',views.update_record, name='update_record'),
    path('delete_record<int:id>',views.delete_record, name='delete_record'),
    path('register/',views.register_views, name='register'),
    path('record/',views.create_record, name='record'),
    path('logout/',views.logout_views, name='logout'),
    path('login/',views.login_views, name='login'),
]
