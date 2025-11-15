from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
import logging
from .models import Review_rating
import random

# @api_view(['GET'])
# def hello_wold(request):
#     return Response({
#         "massage":"hello"
#     })

@api_view(['POST'])
def get_rate(request):
    user_data = request.data
    review = user_data['review']
    #TODO: Pass to AI Model
    rating = str(round(random.uniform(1,5),1))
    data = Review_rating.objects.create(review=review,rating=rating)
    return Response({'id':data.id,'review':data.review,'rating':data.rating})