
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
import csv
from django.http import HttpResponse

from .models import Review
from .forms import ReviewForm

# Import trained machine learning model
from analytics.ml_models.predict import predict_sentiment


# -----------------------------------------
# 1. Display Customer Reviews
# -----------------------------------------

@login_required
def review_list(request):

    reviews = Review.objects.filter(
        user=request.user
    ).order_by('-created_at')

    search_query = request.GET.get('search', '')
    sentiment_filter = request.GET.get('sentiment', '')

    if search_query:
        reviews = reviews.filter(
            product_name__icontains=search_query
        )

    if sentiment_filter:
        reviews = reviews.filter(
            sentiment=sentiment_filter
        )

    for review in reviews:
        review.confidence_display = (
            f"{review.confidence_score * 100:.2f}%"
            if review.confidence_score is not None
            else "Not available"
        )

    context = {
        'reviews': reviews,
        'search_query': search_query,
        'sentiment_filter': sentiment_filter,
    }

    return render(
        request,
        'reviews/review_list.html',
        context
    )

# -----------------------------------------
# 2. Add Review and Perform AI Analysis
# -----------------------------------------

@login_required
def add_review(request):

    if request.method == 'POST':

        form = ReviewForm(request.POST)

        if form.is_valid():

            review = form.save(commit=False)

            review.user = request.user

            # AI Sentiment Prediction
            sentiment, confidence = predict_sentiment(
                review.review_text
            )

            review.sentiment = sentiment

            # Store confidence as decimal (0 to 1)
            review.confidence_score = confidence / 100

            review.save()

            messages.success(
                request,
                f'Review analyzed successfully! Sentiment: {sentiment.upper()}'
            )

            return redirect('review_list')

    else:

        form = ReviewForm()

    return render(
        request,
        'reviews/add_review.html',
        {'form': form}
    )


# -----------------------------------------
# 3. Delete Customer Review
# -----------------------------------------

@login_required
def delete_review(request, review_id):

    if request.method == 'POST':

        review = Review.objects.filter(
            id=review_id,
            user=request.user
        ).first()

        if review:

            review.delete()

            messages.success(
                request,
                'Review deleted successfully.'
            )

    return redirect('review_list')


@login_required
def export_reviews(request):

    reviews = Review.objects.filter(
        user=request.user
    ).order_by('-created_at')

    response = HttpResponse(
        content_type='text/csv'
    )

    response['Content-Disposition'] = (
        'attachment; filename="reviewmind_reviews.csv"'
    )

    writer = csv.writer(response)

    writer.writerow([
        'Product Name',
        'Customer Review',
        'Sentiment',
        'Confidence',
        'Date'
    ])

    for review in reviews:
        confidence = (
            f"{review.confidence_score * 100:.2f}%"
            if review.confidence_score is not None
            else 'Not available'
        )

        writer.writerow([
            review.product_name,
            review.review_text,
            review.sentiment,
            confidence,
            review.created_at.strftime('%d-%m-%Y')
        ])

    return response