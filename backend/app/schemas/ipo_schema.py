from pydantic import BaseModel
from typing import Optional, List
from datetime import date

class SubscriptionBase(BaseModel):
    qib: float
    hni: float
    rii: float
    total: float

class SubscriptionCreate(SubscriptionBase):
    pass

class Subscription(SubscriptionBase):
    id: int
    ipo_id: int

    class Config:
        from_attributes = True

class PredictionBase(BaseModel):
    prob_loss: float
    prob_flat: float
    prob_moderate: float
    prob_high: float
    predicted_class: str

class Prediction(PredictionBase):
    id: int
    ipo_id: int

    class Config:
        from_attributes = True

class IPOBase(BaseModel):
    name: str
    issue_size: float
    offer_price_min: float
    offer_price_max: float
    open_date: date
    close_date: date
    listing_date: Optional[date] = None

class IPOCreate(IPOBase):
    pass

class IPO(IPOBase):
    id: int
    subscription: Optional[Subscription] = None
    prediction: Optional[Prediction] = None

    class Config:
        from_attributes = True
