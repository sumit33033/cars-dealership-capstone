import json
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Dealer, Review

def home(request):
    return HttpResponse('<h1>Cars Dealership</h1><p>Welcome to the dealership application.</p>')

def dealer_data(dealer):
    return {'id': dealer.id, 'name': dealer.name, 'city': dealer.city, 'state': dealer.state,
            'address': dealer.address, 'phone': dealer.phone, 'website': dealer.website}

def get_all_dealers(request):
    return JsonResponse({'dealers': [dealer_data(d) for d in Dealer.objects.all()]})

def get_dealer(request, dealer_id):
    try:
        return JsonResponse(dealer_data(Dealer.objects.get(pk=dealer_id)))
    except Dealer.DoesNotExist:
        return JsonResponse({'error': 'Dealer not found'}, status=404)

def get_dealer_reviews(request, dealer_id):
    reviews = Review.objects.filter(dealer_id=dealer_id).order_by('-created_at')
    return JsonResponse({'reviews': [{'id': r.id, 'name': r.name, 'review': r.review,
        'sentiment': r.sentiment, 'created_at': r.created_at.isoformat()} for r in reviews]})

def get_dealers_by_state(request, state):
    dealers = Dealer.objects.filter(state__iexact=state)
    return JsonResponse({'dealers': [dealer_data(d) for d in dealers]})

@csrf_exempt
def create_review(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=405)
    try:
        data = json.loads(request.body or '{}')
        dealer = Dealer.objects.get(pk=data.get('dealer_id'))
        review = Review.objects.create(dealer=dealer, name=data.get('name', 'Guest'),
            review=data.get('review', ''), purchase=bool(data.get('purchase', False)))
        return JsonResponse({'id': review.id, 'message': 'Review created'}, status=201)
    except Dealer.DoesNotExist:
        return JsonResponse({'error': 'Dealer not found'}, status=404)
    except (ValueError, TypeError, json.JSONDecodeError):
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

@csrf_exempt
def analyze_review(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=405)
    try:
        data = json.loads(request.body or '{}')
        text = data.get('review', '')
        positive = ('fantastic', 'great', 'excellent', 'good', 'love', 'amazing')
        negative = ('bad', 'poor', 'terrible', 'awful', 'hate', 'worst')
        lowered = text.lower()
        sentiment = 'positive' if any(w in lowered for w in positive) else 'negative' if any(w in lowered for w in negative) else 'neutral'
        return JsonResponse({'review': text, 'sentiment': sentiment})
    except (ValueError, TypeError, json.JSONDecodeError):
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
