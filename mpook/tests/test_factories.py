
from rest_framework.test import APITestCase
from ..factory import QueryFactory, ArticleFactory

class QuickTestWithFactories(APITestCase):

    def test_factory_creation(self):

        query = QueryFactory()
        self.assertIsNotNone(query.pk)
        self.assertNotIn('{', query.title)

        article = ArticleFactory()
        self.assertIsNotNone(article.pk)





