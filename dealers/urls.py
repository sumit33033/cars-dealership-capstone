from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('dealers/', views.get_all_dealers, name='get_all_dealers'),
    path('dealers/<int:dealer_id>/', views.get_dealer, name='get_dealer'),
    path('dealers/<int:dealer_id>/reviews/', views.get_dealer_reviews, name='get_dealer_reviews'),
    path('dealers/state/<str:state>/', views.get_dealers_by_state, name='get_dealers_by_state'),
    path('reviews/', views.create_review, name='create_review'),
    path('analyze-review/', views.analyze_review, name='analyze_review'),
]
