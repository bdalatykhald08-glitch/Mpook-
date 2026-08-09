from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import  Profile, Tag, Query, Blog, Article
from .serializers import  ProfileSerializers, TagSerializers, QuerySerializers, BlogSerializers, ArticleSerializers
from django.shortcuts import render


# Create your views here.
def roadmap_view(request):
    target_models = [
        Profile, Tag, Query, Blog, Article
    ]
    context = {}
    for model in target_models:
        
        context_key = f"{model.__name__.lower()}s"

        context[context_key] = model.objects.all()

    return render(request, 'mpook/roadmap.html', context)


def resource_view(request):

    return render(request, 'mpook/resource.html')


class ProfileViewSet(viewsets.ModelViewSet):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializers
    permission_classes = [IsAuthenticated]
    

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    

class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializers
    permission_classes = [IsAuthenticated]
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    

class QueryViewSet(viewsets.ModelViewSet):
    queryset = Query.objects.all()
    serializer_class = QuerySerializers
    permission_classes = [IsAuthenticated]
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class BlogViewSet(viewsets.ModelViewSet):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializers
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    

class ArticleViewSet(viewsets.ModelViewSet):
    queryset = Article.objects.all()
    serializer_class = ArticleSerializers
    permission_classes = [IsAuthenticated]
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    







