from core.models import Contact, Company
from core.database import engine
from sqlmodel import Session, select

def seed_contacts():

    with Session(engine) as session:
        
        fresh  = session.exec(select(Company).where(Company.name == "Fresh & Co.")).first()
        urban  = session.exec(select(Company).where(Company.name == "Urban Market")).first()
        daily  = session.exec(select(Company).where(Company.name == "Daily Harvest")).first()
        
        contacts_to_insert = [
            Contact(name="John Miller", email="john@freshco.com", phone="555-1001", company=fresh),
            Contact(name="Emma Davis", email="emma@urbanmarket.com", phone="555-1002", company=urban),
            Contact(name="Liam Brown", email="liam@dailyharvest.com", phone="555-1003", company=daily),
            Contact(name="Sophia Wilson", email="sophia@gmail.com", phone="555-1004"),  # no company (B2C)
            Contact(name="Noah Johnson", email="noah@hotmail.com", phone="555-1005")   # no company (B2C)
        ]
        session.add_all(contacts_to_insert)
        session.commit()
    
    print("Companies inserted successfully!")