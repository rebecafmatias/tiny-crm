from ..core.models import Company
from sqlmodel import Session
from ..core.database import engine

def seed_companies():
    companies_to_insert = [
        Company(name="Fresh & Co."),
        Company(name="Urban Market"),
        Company(name="Green Valley Foods"),
        Company(name="Daily Harvest"),
        Company(name="Farmhouse Organics")
    ]

    with Session(engine) as session:
        session.add_all(companies_to_insert)
        session.commit()
    
    print("Companies inserted successfully!")
