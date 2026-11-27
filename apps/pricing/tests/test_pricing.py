from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)
def test_price_math():
 r=client.post('/price',json={'nightly_rate':'1000','nights':2,'discount_percent':10,'tax_percent':12,'extra_fees':100});assert r.status_code==200;assert r.json()['total']=='2116.00'
def test_reject_invalid_nights():
 assert client.post('/price',json={'nightly_rate':100,'nights':0}).status_code==422
def test_rank_city_filter():
 r=client.post('/rank',json={'city':'Bengaluru','candidates':[{'id':'a','name':'A','city':'Bengaluru','price':1000,'rating':4.8},{'id':'b','name':'B','city':'Chennai','price':900,'rating':4.9}]});assert len(r.json()['results'])==1
