# type: ignore
from django.urls import path
from . import views
from .models import products
# for images andn medias
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('product/', views.product, name='product'),
    path('products/', views.products, name='products'),  # ✅ Updated
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

