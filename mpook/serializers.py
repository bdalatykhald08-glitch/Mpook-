from rest_framework import serializers
from .models import   Profile, Tag, Query, Blog, Article

class ProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['id', 'user', 'code_field', 'tools_stack', 'created_at', 'picture', 'dev_url', 'is_verified']
        read_only_fields = ['user',  'created_at', 'is_verified']
    

class TagSerializers(serializers.ModelSerializer):
    
    class Meta:
        model = Tag
        fields = ['id', 'name', 'slug']

class QuerySerializers(serializers.ModelSerializer):

    class Meta:
        model = Query
        fields = ['id', 'profile', 'tag', 'user', 'title', 'bug_text', 'explain', 'created_at', 'updated_at']
        read_only_fields = ['user',  'created_at', 'updated_at']
    

    def validate_title(self, value):

        if '{' in value or'}' in value:
           
           raise serializers.ValidationError(" لكي يكون العنوان واضح  {} يجب وضع عنوان السؤال داخل ")
        return value
    

    def validate_explain(self, value):

        if 'AI' in value :

            raise serializers.ValidationError("غير مسموح بكتابة نص الشرح بالذكاء الأصطناعي")
        return value
    
class BlogSerializers(serializers.ModelSerializer):

    class Meta:
        model = Blog
        fields = ['id', 'user', 'profile', 'name', 'description']
        read_only_fields = ['user']

class ArticleSerializers(serializers.ModelSerializer):

    class Meta:
        model = Article
        fields = ['id', 'user', 'blog', 'tag', 'title', 'content', 'url', 'created_at', 'updated_at']
        read_only_fields = ['user',  'created_at', 'updated_at']

    
    def validate_content(self, value):

        if 'AI' in value:

            raise serializers.ValidationError("غير مسموح بكتابة محتوي المقالة بالذكاء الأصطناعي")
        return value






    