from django.db import models


class TimeStamp(models.Model):
 
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
     
    class Meta:
        abstract = True


class UrlLink(models.Model):

    url = models.URLField(max_length=500, blank=True,  null=True, verbose_name='رابط')

    class Meta:
        abstract = True


class Upvote(models.Model):

    upvotes = models.PositiveIntegerField(default=0)

    class Meta:
        abstract = True


class Verified(models.Model):

    verified = models.BooleanField(default=False)

    class Meta:
        abstract = True
        

