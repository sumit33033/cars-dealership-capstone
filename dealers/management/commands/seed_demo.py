from django.core.management.base import BaseCommand
from dealers.models import Dealer,CarMake,CarModel,Review
class Command(BaseCommand):
 help='Load fictional demonstration dealerships and car makes'
 def handle(self,*args,**kwargs):
  for name,city,state in [('Prairie Auto Center','Wichita','Kansas'),('Sunflower Motors','Topeka','Kansas'),('Lakeside Cars','Chicago','Illinois'),('Mountain View Autos','Denver','Colorado')]:
   d,_=Dealer.objects.get_or_create(name=name,defaults={'city':city,'state':state,'address':'100 Demo Road','phone':'+1-555-0100'})
   if not d.reviews.exists():Review.objects.create(dealer=d,name='Demo Customer',review='Fantastic services',sentiment='positive')
  for make,models in {'Toyota':['Corolla','Camry'],'Honda':['Civic','Accord'],'Ford':['Mustang','Explorer']}.items():
   m,_=CarMake.objects.get_or_create(name=make)
   for model in models:CarModel.objects.get_or_create(make=m,name=model,year=2024)
  self.stdout.write(self.style.SUCCESS('Demo data loaded'))
