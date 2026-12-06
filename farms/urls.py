from rest_framework.routers import DefaultRouter
from .views import FarmViewSet,PickPostViewSet


router=DefaultRouter()
router.register('farms',FarmViewSet,basename='farm')
router.register('posts',PickPostViewSet,basename='post')
urlpatterns = router.urls
