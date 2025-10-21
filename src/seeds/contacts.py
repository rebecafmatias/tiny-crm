from ..core.models import Contact
from ..core.database import engine
from sqlmodel import Session 

def seed_contacts():
    contacts_to_insert = [
        Contact(name="John Miller", email="john@freshco.com", phone="555-1001", company=companies[0]),
        Contact(name="Emma Davis", email="emma@urbanmarket.com", phone="555-1002", company=companies[1]),
        Contact(name="Liam Brown", email="liam@dailyharvest.com", phone="555-1003", company=companies[3]),
        Contact(name="Sophia Wilson", email="sophia@gmail.com", phone="555-1004"),  # no company (B2C)
        Contact(name="Noah Johnson", email="noah@hotmail.com", phone="555-1005")   # no company (B2C)
    ]

    with Session(engine) as session:
        session.add_all(contacts_to_insert)
        session.commit()
    
    print("Companies inserted successfully!")