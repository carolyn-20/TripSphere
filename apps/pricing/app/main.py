from datetime import date
from decimal import Decimal, ROUND_HALF_UP
from typing import Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
app=FastAPI(title='TripSphere Pricing & Search Service',version='1.0.0')
class PriceRequest(BaseModel):
 nightly_rate: Decimal=Field(gt=0); nights: int=Field(ge=1,le=365); discount_percent: Decimal=Field(default=0,ge=0,le=100); tax_percent: Decimal=Field(default=12,ge=0,le=100); extra_fees: Decimal=Field(default=0,ge=0)
class PriceResponse(BaseModel): subtotal: Decimal; discount: Decimal; taxes: Decimal; fees: Decimal; total: Decimal
@app.get('/health')
def health(): return {'status':'ok'}
@app.post('/price',response_model=PriceResponse)
def price(data:PriceRequest):
 money=lambda x:x.quantize(Decimal('0.01'),rounding=ROUND_HALF_UP)
 subtotal=money(data.nightly_rate*data.nights); discount=money(subtotal*data.discount_percent/100); taxable=subtotal-discount; taxes=money(taxable*data.tax_percent/100); fees=money(data.extra_fees); return PriceResponse(subtotal=subtotal,discount=discount,taxes=taxes,fees=fees,total=money(taxable+taxes+fees))
class Candidate(BaseModel): id:str; name:str; city:str; price:Decimal; rating:float=Field(ge=0,le=5); available:bool=True
class SearchRequest(BaseModel): city:str; max_price:Optional[Decimal]=None; min_rating:float=0; candidates:list[Candidate]
@app.post('/rank')
def rank(data:SearchRequest):
 items=[c for c in data.candidates if c.city.lower()==data.city.lower() and c.available and (data.max_price is None or c.price<=data.max_price) and c.rating>=data.min_rating]
 # transparent heuristic: rating normalized 65%, affordability 35% relative to cheapest qualifying candidate
 if not items:return {'results':[],'ranking_rule':'65% rating + 35% affordability'}
 lowest=min(c.price for c in items) or Decimal(1)
 def score(c):return (c.rating/5)*.65+(float(lowest/c.price)*.35)
 return {'results':[{'property':c.model_dump(),'score':round(score(c),4)} for c in sorted(items,key=score,reverse=True)],'ranking_rule':'65% rating + 35% affordability'}
