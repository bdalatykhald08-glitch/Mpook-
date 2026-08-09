import factory 
from django.contrib.auth.models import User
from factory.faker import faker
from .models import *
from factory.fuzzy import FuzzyChoice
from django.utils import timezone
from factory.fuzzy import FuzzyDate, FuzzyDateTime, FuzzyNaiveDateTime
from datetime import date, datetime, time, timedelta



class UserFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = User
    
    username = factory.Faker('user_name')
    email = factory.Faker('email')
    password = factory.PostGenerationMethodCall('set_password', 'password23')


class ProfileFactory(factory.django.DjangoModelFactory):

    class Meta:
        model = Profile
    
    user = factory.SubFactory(UserFactory)
    code_field = 'backend'
    tools_stack = 'python'
    dev_url = 'https//YouTube.com'
    is_verified = False
    

class TagFactory(factory.django.DjangoModelFactory):

    class Meta:
        model = Tag

    name = factory.Sequence(lambda n: f'python_{n}')
    slug = factory.Sequence(lambda n: f'python_{n}')

class QueryFactory(factory.django.DjangoModelFactory):

    class Meta:
        model = Query

    profile = factory.SubFactory(ProfileFactory)
    user = factory.LazyAttribute(lambda o: o.profile.user)
    title = factory.Sequence(lambda n: f'how to dev mobile app {n}')
    bug_text = 'I don not know the good language for this app android'
    explain = 'learn one of this language Kottlen, Dart'
    
    @factory.post_generation
    def tag(self, create, extracted, **kwargs):
        if not create:
            return
        
        if extracted:
            for tags in extracted:
                self.tag.add(tags)

        else:
            self.tag.add(TagFactory())

class BlogFactory(factory.django.DjangoModelFactory):

    class Meta:
        model = Blog

    profile = factory.SubFactory(ProfileFactory)   
    user = factory.LazyAttribute(lambda o: o.profile.user)
    name = factory.Sequence(lambda n: f'kodno_{n}')
    description = 'blog for information about AI tools'

class ArticleFactory(factory.django.DjangoModelFactory):

    class Meta:
        model = Article
    
    blog = factory.SubFactory(BlogFactory)
    user = factory.LazyAttribute(lambda o: o.blog.user)
    title = factory.Sequence(lambda n: f'how to make new Ai Tool{n}')
    content = 'Knowledge on LLm and Python'
    url = factory.Sequence(lambda n: f'https://YouTube.com {n}')
    
    
    @factory.post_generation
    def tag(self, create, extracted, **kwargs):
        if not create:
            return
        
        if extracted:
            for tags in extracted:
                self.tag.add(tags)

        else:
            self.tag.add(TagFactory())













