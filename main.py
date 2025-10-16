from typing import Optional
from sqlmodel import Field, Session, SQLModel, create_engine, Relationship


class Company(SQLModel, table=True):
    company_id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    contacts: list["Contact"] = Relationship(back_populates="company")


class Contact(SQLModel, table=True):
    contact_id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    email: str
    phone: str
    company_id: Optional[int] = Field(default=None, foreign_key="company.company_id")
    company: Optional[Company] = Relationship(back_populates="contacts")