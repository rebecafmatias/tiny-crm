from typing import Optional
from sqlmodel import Field, SQLModel, Relationship
from datetime import date


class Company(SQLModel, table=True):
    company_id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    contacts: list["Contact"] = Relationship(back_populates="company")
    interactions: list["Interaction"] = Relationship(back_populates="company")


class Contact(SQLModel, table=True):
    contact_id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    email: str = Field(unique=True, index=True)
    phone: str
    company_id: Optional[int] = Field(default=None, foreign_key="company.company_id", index=True)
    company: Optional["Company"] = Relationship(back_populates="contacts")
    interactions: list["Interaction"] = Relationship(back_populates="contact")

class Interaction(SQLModel, table=True):
    interaction_id: Optional[int] = Field(default=None, primary_key=True)
    date_reference: date = Field(default_factory=date.today)
    type : str
    notes: Optional[str]
    contact_id: Optional[int] = Field(default=None,foreign_key="contact.contact_id", index=True)
    company_id: Optional[int] = Field(default=None, foreign_key="company.company_id", index=True)
    contact: Optional["Contact"] = Relationship(back_populates="interactions")
    company: Optional["Company"] = Relationship(back_populates="interactions")

