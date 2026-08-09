from django.test import TestCase
from django.contrib.auth.models import User
from mpook.models import  Profile, Tag, Query, Blog, Article


class AllModelsQuickTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='Otay', password='mook55')
        self.other_user = User.objects.create_user(username='ReviewUser', password='ook22')
        
        self.profile = Profile.objects.create(user=self.user,  code_field='backend', tools_stack='python, django')
        self.tag = Tag.objects.create(name='django', slug='python')
        self.query = Query.objects.create(user=self.user, profile=self.profile, title='why learn code on django need time', bug_text='there is many file when installed django and do not know how to use it', explain='it is simple just begin you know orm and drf')
        self.blog = Blog.objects.create(profile=self.profile, user=self.user, name='knood')
        self.article = Article.objects.create(blog=self.blog, user=self.user, title='Lenix', content='how to use system lenix', url='https://www.bing.com/')
        
        self.tag.tag_query.add(self.query)
        self.tag.tag_article.add(self.article)
    
    def test_all_models_creation_and_str(self):
        all_objects = [self.profile, self.tag, self.query, self.blog, self.article]
        for obj in all_objects:
            self.assertTrue(str(obj))
            self.assertIsNotNone(obj.pk)
       
    def test_specific_str_outcomes(self):
       
       self.assertEqual(str(self.tag), 'django')
       self.assertEqual(str(self.blog), 'knood')
       
        
        
    
              











