
from django.db import models
from django.contrib.auth.models import User
from reviews.models import Review


class AnalysisResult(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    review = models.ForeignKey(
        Review,
        on_delete=models.CASCADE,
        related_name='analysis_results'
    )

    predicted_sentiment = models.CharField(max_length=20)

    confidence = models.FloatField()

    model_name = models.CharField(max_length=100)

    analyzed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.predicted_sentiment
