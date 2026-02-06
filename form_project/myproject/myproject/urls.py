
from django.contrib import admin
from django.urls import path
from myapp.views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('DepartmentPage/',DepartmentPage,name='DepartmentPage'),
    path('DepartmentAdd/',DepartmentAdd,name='DepartmentAdd'),
    path('infoaddpage/',infoaddpage,name='infoaddpage'),
    path('depedit/<int:id>',depedit,name='depedit'),
    path('depdelete/<int:id>',depdelete,name='depdelete'),

    path('infoList/',infoList,name='infoList'),
    path('infoedit/<int:id>',infoedit,name='infoedit'),
    path('infodelete/<int:id>',infodelete,name='infodelete'),
    
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
