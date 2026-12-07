
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from reviews.models import Review


@login_required
def dashboard_view(request):

    reviews = Review.objects.filter(user=request.user)

    total_reviews = reviews.count()

    positive_reviews = reviews.filter(
        sentiment='positive'
    ).count()

    negative_reviews = reviews.filter(
        sentiment='negative'
    ).count()

    neutral_reviews = reviews.filter(
        sentiment='neutral'
    ).count()

    recent_reviews = reviews.order_by('-created_at')[:5]

    # Debug information
    print("\n========== DASHBOARD DATA CHECK ==========")
    print("Username:", request.user.username)
    print("User ID:", request.user.id)
    print("Total Reviews:", total_reviews)
    print("Positive Reviews:", positive_reviews)
    print("Negative Reviews:", negative_reviews)
    print("Neutral Reviews:", neutral_reviews)
    print("Review IDs:", list(reviews.values_list('id', flat=True)))
    print("==========================================\n")

    context = {
        'total_reviews': total_reviews,
        'positive_reviews': positive_reviews,
        'negative_reviews': negative_reviews,
        'neutral_reviews': neutral_reviews,
        'recent_reviews': recent_reviews,
    }

    return render(
        request,
        'dashboard/dashboard.html',
        context
    )
