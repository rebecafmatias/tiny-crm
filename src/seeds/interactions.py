from datetime import date
from ..core.models import Interaction
from ..core.database import engine
from sqlmodel import Session

def seed_interactions():
    interactions = [
        Interaction(
            type="Call",
            notes="Discussed seasonal fruit pricing and delivery schedules.",
            date_reference=date(2025, 10, 20),
            contact=contacts[0],
            company=contacts[0].company
        ),
        Interaction(
            type="Email",
            notes="Sent updated catalog with new organic products.",
            date_reference=date(2025, 10, 21),
            contact=contacts[1],
            company=contacts[1].company
        ),
        Interaction(
            type="Meeting",
            notes="Visited the store to showcase new apple varieties.",
            date_reference=date(2025, 10, 19),
            contact=contacts[2],
            company=contacts[2].company
        ),
        Interaction(
            type="SMS",
            notes="Confirmed home delivery for weekend order.",
            date_reference=date(2025, 10, 21),
            contact=contacts[3],
        )
    ]

    with Session(engine) as session:
        session.add_all(interactions)
        session.commit()

    print("Interactions inserted successfully!")

