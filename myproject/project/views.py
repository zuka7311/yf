# views.py
from django.views import View
from django.http import JsonResponse
from django.forms.models import model_to_dict
from .models import Review
import json


class ReviewView(View):

    def get(self, request):
        reviews = Review.objects.all()
        data = [model_to_dict(review) for review in reviews]
        return JsonResponse(data, safe=False)


    def post(self, request):
        body = json.loads(request.body)

        review = Review.objects.create(
            text=body.get("text"),
            rating=body.get("rating")
        )

        return JsonResponse(model_to_dict(review), status=201)


    def delete(self, request, review_id):
        try:
            review = Review.objects.get(id=review_id)
            review.delete()
            return JsonResponse({"message": "Deleted successfully"})
        except Review.DoesNotExist:
            return JsonResponse({"error": "Not found"}, status=404)