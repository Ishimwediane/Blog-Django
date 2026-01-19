from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import BlogPost
from .serializers import BlogPostSerializer

class BlogPostViewSet(viewsets.ModelViewSet):
    queryset=BlogPost.objects.all()
    serializer_class=BlogPostSerializer
    
    def get_queryset(self):
      queryset=super().get_queryset()
      author=self.request.query_params.get("author")
      title=self.request.query_params.get("title")
      if author:
        queryset=queryset.filter(author=author)
      if title:
        queryset=queryset.filter(title=title)
      return queryset
    

   