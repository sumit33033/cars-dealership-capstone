from django.urls import path
from . import views
urlpatterns=[
 path('',views.home,name='home'),
 path('dealer/<int:dealer_id>/',views.dealer_page,name='dealer_page'),
 path('dealer/<int:dealer_id>/review/',views.post_review_page,name='post_review_page'),
 path('api/dealers/',views.get_all_dealers),
 path('api/dealers/<int:dealer_id>/',views.get_dealer),
 path('api/dealers/<int:dealer_id>/reviews/',views.get_dealer_reviews),
 path('api/dealers/state/<str:state>/',views.get_dealers_by_state),
 path('api/carmakes/',views.get_all_car_makes),
 path('api/analyze-review/',views.analyze_review),
 path('api/reviews/',views.create_review),
 path('api/register/',views.register_user),
 path('api/login/',views.login_user),
 path('api/logout/',views.logout_user),
 path('api/user/',views.current_user),
]
