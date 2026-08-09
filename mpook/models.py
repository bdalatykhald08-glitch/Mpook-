from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Profile(models.Model):
     
    CODES_FIELD = [('backend', 'BACKEND'), ('frontend', 'FRONTEND'), ('fullstack', 'FULLSTACK'), ('mobile_dev', 'MOBILE_DEV'), ('desktop_dev', 'DESKTOP'),
                   ('game_dev', 'GAME_DEV'), ('devops_cloud', 'DEVOPS_CLOUD'), ('Cybersecurity', 'CYBERSECUIRTY'), 
                   ('Ai & Data Engineering', 'AI & DATA'), ('embedded_iot', 'EMBEDDED_IOT'), ('blockchain', 'BLOCK_CHAIN'), ('qa_testing', 'TESTSING')]


    user = models.OneToOneField(User, on_delete=models.PROTECT, verbose_name='الملف الشخصي', related_name='user_profile')
    code_field = models.CharField(max_length=100, choices=CODES_FIELD, verbose_name='مجالات برمجة', help_text='يجب أن يكون تخصصك في مجال برمجي و متعلق بالبرمجة مثل الأمن المعلومات والذكاء الأصطناعي')
    tools_stack = models.CharField(max_length=200, blank=True, help_text='python-django-postersql')
    picture = models.ImageField(upload_to='profile_pic/', blank=True, null=True, verbose_name='صورة ملف الشخصي')
    dev_url = models.URLField(max_length=500, blank=True,  null=True, verbose_name='رابط أعمالك', help_text='link website portfolio for Dev like github')
    created_at = models.DateTimeField(auto_now_add=True)
    is_verified = models.BooleanField(default=False)
    

    def __str__(self):
        return self.code_field
    
    class Meta:
        ordering = ['code_field']

        

class Tag(models.Model):
    
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)


    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']
    

class Query(models.Model):
    
    profile = models.ForeignKey(Profile, on_delete=models.PROTECT, related_name='profile_query')
    tag = models.ManyToManyField(Tag, related_name='tag_query')
    user = models.ForeignKey(User, on_delete=models.PROTECT, verbose_name='كاتب',  related_name='user_query')
    title = models.CharField(max_length=85, verbose_name='عنوان', help_text='صيغة عنوان السؤال في أطار حل مشكلة منطقية في الأكواد')
    bug_text = models.TextField(max_length=500, verbose_name='الخلل في الأكواد')
    explain = models.TextField(max_length=500, verbose_name='شرح منطقي')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-created_at']
        

class Blog(models.Model):

    user = models.ForeignKey(User, on_delete=models.PROTECT, verbose_name='صاحب المدونة', related_name='user_blog')
    profile = models.ForeignKey(Profile, on_delete=models.PROTECT, related_name='profile_blog')
    name = models.CharField(max_length=80, verbose_name='اسم المدونة', unique=True)
    description = models.TextField(max_length=350, verbose_name='وصف المدونة')
     

    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']

        
class Article(models.Model):
    
    user = models.ForeignKey(User, on_delete=models.PROTECT, verbose_name='كاتب المقال', related_name='user_article')
    blog = models.ForeignKey(Blog, on_delete=models.PROTECT, related_name='blog_article')
    tag = models.ManyToManyField(Tag, related_name='tag_article')
    title = models.CharField(max_length=80, verbose_name='عنوان المقال', help_text='عنوان المقال لموضوع تقني يتعلق بالبرمجة')
    content = models.TextField(max_length=1000, verbose_name='محتوي المفال')
    url = models.URLField(max_length=300, blank=True,  null=True, verbose_name='رابط')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-created_at']
        



