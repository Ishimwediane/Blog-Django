from rest_framework import serializers
from .models import BlogPost

class BlogPostSerializer(serializers.ModelSerializer):
    class Meta:
        model=BlogPost
        fields="__all__"
    
    def validate_title(self,value):
        if not value.strip():
            raise serializers.ValidationError("Title cannot be empty")
        elif BlogPost.objects.filter(title=value).exists():
            raise serializers.ValidationError("Title must be unique")
        return value
    
    def validate_content(self,value):
        if len(value)<10:
            raise serializers.ValidationError("Content must be at least 10 characters long")
        return value
    
    def validate_author(self,value):
        if not value.strip():
            raise serializers.ValidationError("Author cannot be empty")
        return value    
    
    def validate(self,data):
        if data.get('published') and data.get('author','').lower()=='unknown':
            raise serializers.ValidationError("Anonymous author cannot be published")
        return data
    