from django.urls import  path, include
from .views import   ProfileViewSet,  TagViewSet, QueryViewSet, BlogViewSet, ArticleViewSet
from rest_framework.routers import DefaultRouter

from .views import roadmap_view, resource_view

router = DefaultRouter()


router.register(r'profiles', ProfileViewSet, basename='profile'),
router.register(r'tags', TagViewSet, basename='tag'),
router.register(r'queries', QueryViewSet, basename='query'),
router.register(r'blogs', BlogViewSet, basename='blog'),
router.register(r'articles', ArticleViewSet, basename='article'),
urlpatterns = [
    path('', include(router.urls)), 
    path('roadmap', roadmap_view, name='roadmap'),
    path('resource/', resource_view, name='resource'),
]
