from django.contrib import admin
from .models import Dealer,Review,CarMake,CarModel
@admin.register(Dealer)
class DealerAdmin(admin.ModelAdmin):
 list_display=('name','city','state');list_filter=('state',);search_fields=('name','city','state')
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
 list_display=('dealer','name','sentiment','created_at')
admin.site.register(CarMake);admin.site.register(CarModel)
