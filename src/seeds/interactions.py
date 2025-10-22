from datetime import date
from core.models import Interaction, Contact
from core.database import engine
from sqlmodel import Session, select

def seed_interactions():
    with Session(engine) as session:
        
        john   = session.exec(select(Contact).where(Contact.email == "john@freshco.com")).first()
        emma   = session.exec(select(Contact).where(Contact.email == "emma@urbanmarket.com")).first()
        liam   = session.exec(select(Contact).where(Contact.email == "liam@dailyharvest.com")).first()
        sophia = session.exec(select(Contact).where(Contact.email == "sophia@gmail.com")).first()

        interactions_to_insert = [
            Interaction(
                type="Call",
                notes="Discussed seasonal fruit pricing and delivery schedules.",
                date_reference=date(2025, 10, 20),
                contact_id=john.contact_id,
                company_id=john.company_id
            ),
            Interaction(
                type="Email",
                notes="Sent updated catalog with new organic products.",
                date_reference=date(2025, 10, 21),
                contact_id=emma.contact_id,
                company_id=emma.company_id
            ),
            Interaction(
                type="Meeting",
                notes="Visited the store to showcase new apple varieties.",
                date_reference=date(2025, 10, 19),
                contact_id=liam.contact_id,
                company_id=liam.company_id
            ),
            Interaction(
                type="SMS",
                notes="Confirmed home delivery for weekend order.",
                date_reference=date(2025, 10, 21),
                contact_id=sophia.contact_id,
                company_id=sophia.company_id  # pode ser None (B2C)
            )
        ]

        session.add_all(interactions_to_insert)
        session.commit()

    print("Interactions inserted successfully!")

