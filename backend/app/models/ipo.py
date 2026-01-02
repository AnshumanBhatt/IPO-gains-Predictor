from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey
from sqlalchemy.orm import relationship
from backend.app.db.session import Base

class IPO(Base):
    __tablename__ = "ipos"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    issue_size = Column(Float) # In Crores
    offer_price_min = Column(Float)
    offer_price_max = Column(Float)
    open_date = Column(Date)
    close_date = Column(Date)
    listing_date = Column(Date, nullable=True)
    
    subscription = relationship("Subscription", back_populates="ipo", uselist=False)
    prediction = relationship("Prediction", back_populates="ipo", uselist=False)

class Subscription(Base):
    __tablename__ = "subscriptions"

    id = Column(Integer, primary_key=True, index=True)
    ipo_id = Column(Integer, ForeignKey("ipos.id"))
    qib = Column(Float)
    hni = Column(Float)
    rii = Column(Float)
    total = Column(Float)
    
    ipo = relationship("IPO", back_populates="subscription")

class Prediction(Base):
    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)
    ipo_id = Column(Integer, ForeignKey("ipos.id"))
    prob_loss = Column(Float)
    prob_flat = Column(Float)
    prob_moderate = Column(Float)
    prob_high = Column(Float)
    predicted_class = Column(String)
    
    ipo = relationship("IPO", back_populates="prediction")
