
from rest_framework import routers
from .api import ProductoViewSet
from django.urls import path, include

router = routers.DefaultRouter()
router.register('api/productos', ProductoViewSet, 'productos')

urlpatterns = router.urls
