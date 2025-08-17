from rest_framework.routers import DefaultRouter
from .views import FollowViewSet, NotificationViewSet



router = DefaultRouter()
router.register("follows", FollowViewSet, basename="follows")
router.register("notifications", NotificationViewSet, basename="notifications")

urlpatterns = router.urls
