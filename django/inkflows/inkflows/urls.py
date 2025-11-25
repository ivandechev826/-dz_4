from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from employees import views
import debug_toolbar

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('employees/', views.employee_list, name='employee_list'),
    path('employees/<int:employee_id>/', views.employee_detail, name='employee_detail'),]

if settings.DEBUG:
    urlpatterns = [path('__debug__/', include(debug_toolbar.urls)),] + urlpatterns

    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
