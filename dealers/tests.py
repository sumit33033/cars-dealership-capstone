from django.test import TestCase,Client
from .models import Dealer
class DealerTests(TestCase):
 def setUp(self):self.dealer=Dealer.objects.create(name='Test Motors',city='Wichita',state='Kansas')
 def test_dealer_list(self):
  r=self.client.get('/api/dealers/');self.assertEqual(r.status_code,200);self.assertEqual(r.json()['dealers'][0]['name'],'Test Motors')
 def test_filter(self):self.assertEqual(len(self.client.get('/api/dealers/state/Kansas/').json()['dealers']),1)
 def test_sentiment(self):
  r=self.client.post('/api/analyze-review/',data='{"review":"Fantastic services"}',content_type='application/json');self.assertEqual(r.json()['sentiment'],'positive')
 def test_registration(self):
  r=self.client.post('/api/register/',data='{"username":"tester","email":"test@example.com","password":"strong-test-pass-123"}',content_type='application/json');self.assertEqual(r.status_code,201)
