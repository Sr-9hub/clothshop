from rest_framework.routers import DefaultRouter
from .views import UserViewset, RegisterViewset

router = DefaultRouter()
router.register(r'users', UserViewset)
router.register(r'register', RegisterViewset, basename='register')

urlpatterns = router.urls
