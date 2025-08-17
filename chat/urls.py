from rest_framework.routers import DefaultRouter
from .views import ChatThreadViewSet

router = DefaultRouter()
router.register("threads", ChatThreadViewSet, basename="chat-thread")

urlpatterns = router.urls
