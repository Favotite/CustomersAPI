"""
Run this file ONCE if you want to replace the existing customers table
and insert the five sample customers through SQLAlchemy.

WARNING: This drops the existing customers table and its records.
It does not drop the customers_db database or any other tables.
"""

from sqlalchemy.orm import Session

import models
from database import Base, engine

print("Removing the existing customers table, if it exists...")
models.Customer.__table__.drop(bind=engine, checkfirst=True)

print("Creating the customers table from models.py...")
Base.metadata.create_all(bind=engine)

sample_customers = [
    models.Customer(
        name="John Okafor",
        email="john@gmail.com",
        phone="08012345678",
        city="Lagos"
    ),
    models.Customer(
        name="Mary Adeyemi",
        email="mary@gmail.com",
        phone="08023456789",
        city="Abuja"
    ),
    models.Customer(
        name="David Eze",
        email="david@gmail.com",
        phone="08034567890",
        city="Enugu"
    ),
    models.Customer(
        name="Grace Bello",
        email="grace@gmail.com",
        phone="08045678901",
        city="Kano"
    ),
    models.Customer(
        name="Peter Musa",
        email="peter@gmail.com",
        phone="08056789012",
        city="Ibadan"
    ),
]

with Session(engine) as db:
    db.add_all(sample_customers)
    db.commit()

    print("\nCustomers added successfully:")
    customers = db.query(models.Customer).order_by(models.Customer.id).all()
    for customer in customers:
        print(
            f"{customer.id}: {customer.name} | "
            f"{customer.email} | {customer.phone} | {customer.city}"
        )

print("\nDatabase setup and sample data insertion completed.")
