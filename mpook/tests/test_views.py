from rest_framework.test import APITestCase
from django.urls import reverse
from rest_framework import status



class ProfileTest(APITestCase):
    def test_create_profile(self):       
        
        url = reverse('profile-list')
        response = self.client.post(url, data={})
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


class TagTest(APITestCase):
    def test_create_tag(self):
        
        url = reverse('tag-list')
        response = self.client.post(url, data={})
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


class QueryTest(APITestCase):
    def test_create_query(self):

        url = reverse('query-list')
        response = self.client.post(url, data={})
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


class BlogTest(APITestCase):
    def test_look_blog(self):
        
        url = reverse('blog-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


class ArticleTest(APITestCase):
    def test_create_review(self):
        
        url = reverse('article-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)




















