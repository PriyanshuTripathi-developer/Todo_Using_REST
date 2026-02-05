from django.urls import path , include
from rest_framework.routers import DefaultRouter
from .views import TaskViewSet,index

router = DefaultRouter()
router.register('Tasks', TaskViewSet , basename='Task')

urlpatterns = [
    path('', include(router.urls)),
    path("home/", index, name="index"),
]