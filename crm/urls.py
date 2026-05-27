from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('crm_app.urls')),
]



from django.conf.urls import handler404
handler404= 'crm_app.views.page404'