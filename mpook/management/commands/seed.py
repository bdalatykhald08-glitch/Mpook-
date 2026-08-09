from django.core.management.base import BaseCommand
from mpook.factory import *
from mpook.models import *
import random
from django.contrib.auth import get_user_model

class Command(BaseCommand):
    help = "make fake data for mpook platform"

    def handle(self, *args, **kwargs):
        self.stdout.write("Starting to generate fake data....")
        
        QueryFactory.create_batch(15)
        ArticleFactory.create_batch(8)

        self.stdout.write(self.style.SUCCESS("Successfully generated fake data"))

        