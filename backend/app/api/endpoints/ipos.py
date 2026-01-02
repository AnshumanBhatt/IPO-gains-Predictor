from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from typing import List

from backend.app.db.session import get_db
from backend.app.models.ipo import IPO, Subscription, Prediction
from backend.app.schemas import ipo_schema
from backend.app.services.ml_service import ml_service

router = APIRouter()

@router.get("/", response_model=List[ipo_schema.IPO])
async def read_ipos(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(IPO).options(selectinload(IPO.subscription), selectinload(IPO.prediction)).offset(skip).limit(limit))
    ipos = result.scalars().all()
    return ipos

@router.post("/", response_model=ipo_schema.IPO)
async def create_ipo(ipo: ipo_schema.IPOCreate, db: AsyncSession = Depends(get_db)):
    db_ipo = IPO(**ipo.dict())
    db.add(db_ipo)
    await db.commit()
    await db.refresh(db_ipo)
    return db_ipo

@router.get("/{ipo_id}", response_model=ipo_schema.IPO)
async def read_ipo(ipo_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(IPO).options(selectinload(IPO.subscription), selectinload(IPO.prediction)).filter(IPO.id == ipo_id))
    ipo = result.scalars().first()
    if ipo is None:
        raise HTTPException(status_code=404, detail="IPO not found")
    return ipo

@router.post("/{ipo_id}/subscription", response_model=ipo_schema.Prediction)
async def update_subscription(ipo_id: int, sub: ipo_schema.SubscriptionCreate, db: AsyncSession = Depends(get_db)):
    # Check if IPO exists
    result = await db.execute(select(IPO).filter(IPO.id == ipo_id))
    ipo = result.scalars().first()
    if not ipo:
        raise HTTPException(status_code=404, detail="IPO not found")

    # Update or Create Subscription
    # Check if exists
    result_sub = await db.execute(select(Subscription).filter(Subscription.ipo_id == ipo_id))
    db_sub = result_sub.scalars().first()
    
    if db_sub:
        db_sub.qib = sub.qib
        db_sub.hni = sub.hni
        db_sub.rii = sub.rii
        db_sub.total = sub.total
    else:
        db_sub = Subscription(ipo_id=ipo_id, **sub.dict())
        db.add(db_sub)
    
    await db.commit()
    await db.refresh(db_sub)

    # Run Prediction
    prediction_result = ml_service.predict(
        qib=db_sub.qib,
        hni=db_sub.hni,
        rii=db_sub.rii,
        total=db_sub.total,
        issue_size=ipo.issue_size
    )

    # Save Prediction
    # Check if exists
    result_pred = await db.execute(select(Prediction).filter(Prediction.ipo_id == ipo_id))
    db_pred = result_pred.scalars().first()

    if db_pred:
        for k, v in prediction_result.items():
            setattr(db_pred, k, v)
    else:
        db_pred = Prediction(ipo_id=ipo_id, **prediction_result)
        db.add(db_pred)
    
    await db.commit()
    await db.refresh(db_pred)
    
    return db_pred
