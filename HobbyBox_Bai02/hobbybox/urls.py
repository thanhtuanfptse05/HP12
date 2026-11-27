from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    # Điều hướng tạm thời trang gốc về /login/ ở Bài 2 (sẽ thay bằng trang chủ ở Bài 4).
    path('', RedirectView.as_view(pattern_name='store:login', permanent=False)),
    path('', include('store.urls', namespace='store')),
]
