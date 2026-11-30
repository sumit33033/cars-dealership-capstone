import json
from django.http import JsonResponse
from django.shortcuts import render,get_object_or_404,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.models import User
from django.views.decorators.http import require_GET,require_POST
from django.db import IntegrityError
from .models import Dealer,Review,CarMake

def dealer_dict(d):return {'id':d.pk,'name':d.name,'city':d.city,'state':d.state,'address':d.address,'phone':d.phone,'website':d.website}
def sentiment(text):
 positive=('fantastic','great','excellent','good','love','amazing','helpful')
 negative=('bad','poor','terrible','awful','hate','worst')
 t=text.lower();return 'positive' if any(x in t for x in positive) else 'negative' if any(x in t for x in negative) else 'neutral'
def payload(request):
 try:return json.loads(request.body or '{}')
 except (ValueError,UnicodeDecodeError):return {}

def home(request):return render(request,'home.html',{'dealers':Dealer.objects.all().order_by('name'),'states':Dealer.objects.values_list('state',flat=True).distinct().order_by('state')})
def dealer_page(request,dealer_id):return render(request,'dealer.html',{'dealer':get_object_or_404(Dealer,pk=dealer_id),'reviews':Review.objects.filter(dealer_id=dealer_id).order_by('-created_at')})
def post_review_page(request,dealer_id):
 dealer=get_object_or_404(Dealer,pk=dealer_id)
 if request.method=='POST' and request.user.is_authenticated:
  body=request.POST.get('review','').strip()
  if body:Review.objects.create(dealer=dealer,user=request.user,name=request.user.username,review=body,sentiment=sentiment(body),purchase=request.POST.get('purchase')=='on')
  return redirect('dealer_page',dealer_id=dealer_id)
 return render(request,'post_review.html',{'dealer':dealer})
@require_GET
def get_all_dealers(request):return JsonResponse({'dealers':[dealer_dict(d) for d in Dealer.objects.all()]})
@require_GET
def get_dealer(request,dealer_id):return JsonResponse(dealer_dict(get_object_or_404(Dealer,pk=dealer_id)))
@require_GET
def get_dealer_reviews(request,dealer_id):
 get_object_or_404(Dealer,pk=dealer_id)
 return JsonResponse({'reviews':[{'id':r.pk,'dealer_id':r.dealer_id,'name':r.name,'review':r.review,'sentiment':r.sentiment} for r in Review.objects.filter(dealer_id=dealer_id)]})
@require_GET
def get_dealers_by_state(request,state):return JsonResponse({'dealers':[dealer_dict(d) for d in Dealer.objects.filter(state__iexact=state)]})
@require_GET
def get_all_car_makes(request):return JsonResponse({'car_makes':[{'id':m.id,'name':m.name,'models':[{'id':x.id,'name':x.name,'year':x.year} for x in m.models.all()]} for m in CarMake.objects.prefetch_related('models')]})
@require_POST
def analyze_review(request):
 d=payload(request);body=d.get('review',d.get('text',''))
 return JsonResponse({'review':body,'sentiment':sentiment(body)})
@require_POST
def create_review(request):
 if not request.user.is_authenticated:return JsonResponse({'error':'Login required'},status=401)
 d=payload(request);dealer=get_object_or_404(Dealer,pk=d.get('dealer_id'))
 body=d.get('review','').strip()
 if not body:return JsonResponse({'error':'Review required'},status=400)
 r=Review.objects.create(dealer=dealer,user=request.user,name=request.user.username,review=body,sentiment=sentiment(body),purchase=bool(d.get('purchase',False)))
 return JsonResponse({'id':r.pk,'message':'Review created'},status=201)
@require_POST
def register_user(request):
 d=payload(request)
 if not all(d.get(x) for x in ('username','email','password')):return JsonResponse({'error':'Username, email and password required'},status=400)
 try:u=User.objects.create_user(username=d['username'],email=d['email'],password=d['password'],first_name=d.get('first_name',''),last_name=d.get('last_name',''))
 except IntegrityError:return JsonResponse({'error':'Username already exists'},status=409)
 return JsonResponse({'id':u.pk,'username':u.username},status=201)
@require_POST
def login_user(request):
 d=payload(request);u=authenticate(request,username=d.get('username'),password=d.get('password'))
 if u is None:return JsonResponse({'error':'Invalid credentials'},status=401)
 login(request,u);return JsonResponse({'username':u.username,'status':'logged in'})
@require_POST
def logout_user(request):
 logout(request);return JsonResponse({'status':'logged out'})
@require_GET
def current_user(request):return JsonResponse({'authenticated':request.user.is_authenticated,'username':request.user.username if request.user.is_authenticated else None})
