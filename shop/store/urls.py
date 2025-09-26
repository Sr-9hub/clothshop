from rest_framework.routers import DefaultRouter
from .views import StoreViewset, ClothingViewset

router = DefaultRouter()
router.register(r'stores', StoreViewset)
router.register(r'clothes', ClothingViewset)

urlpatterns = router.urls