import asyncio
import sys
import os
from datetime import date, timedelta

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from backend.app.db.session import engine, Base, AsyncSessionLocal
from backend.app.models.ipo import IPO, Subscription, Prediction

async def seed_data():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

    async with AsyncSessionLocal() as db:
        # 1. Tata Technologies (High Gain)
        tata = IPO(
            name="Tata Technologies",
            issue_size=3042.51,
            offer_price_min=475,
            offer_price_max=500,
            open_date=date(2023, 11, 22),
            close_date=date(2023, 11, 24),
            listing_date=date(2023, 11, 30)
        )
        db.add(tata)
        await db.commit()
        await db.refresh(tata)

        tata_sub = Subscription(
            ipo_id=tata.id,
            qib=203.41,
            hni=62.11,
            rii=16.5,
            total=69.43
        )
        db.add(tata_sub)
        
        tata_pred = Prediction(
            ipo_id=tata.id,
            prob_loss=0.01,
            prob_flat=0.05,
            prob_moderate=0.10,
            prob_high=0.84,
            predicted_class="High"
        )
        db.add(tata_pred)

        # 2. Paytm (Loss)
        paytm = IPO(
            name="One97 Communications (Paytm)",
            issue_size=18300,
            offer_price_min=2080,
            offer_price_max=2150,
            open_date=date(2021, 11, 8),
            close_date=date(2021, 11, 10),
            listing_date=date(2021, 11, 18)
        )
        db.add(paytm)
        await db.commit() # Get ID
        await db.refresh(paytm)

        paytm_sub = Subscription(
            ipo_id=paytm.id,
            qib=2.79,
            hni=0.24,
            rii=1.66,
            total=1.89
        )
        db.add(paytm_sub)
        
        paytm_pred = Prediction(
            ipo_id=paytm.id,
            prob_loss=0.75,
            prob_flat=0.15,
            prob_moderate=0.08,
            prob_high=0.02,
            predicted_class="Loss"
        )
        db.add(paytm_pred)

        # 3. Swiggy (Hypothetical - Upcoming)
        swiggy = IPO(
            name="Swiggy Limited",
            issue_size=4000,
            offer_price_min=320,
            offer_price_max=350,
            open_date=date.today() + timedelta(days=5),
            close_date=date.today() + timedelta(days=8),
            listing_date=None
        )
        db.add(swiggy)
        # No subscription/prediction yet
        
        await db.commit()
        print("Seeding Complete")

if __name__ == "__main__":
    asyncio.run(seed_data())
