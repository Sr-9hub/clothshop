from rest_framework.routers import DefaultRouter
from .views import CustomerViewset, CartViewset

router = DefaultRouter()
router.register(r'customers', CustomerViewset)
router.register(r'carts', CartViewset)

urlpatterns = router.urls