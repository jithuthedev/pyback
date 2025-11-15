from django.db import models

class Review_rating(models.Model):
    review = models.TextField()
    rating = models.TextField()
    
  
