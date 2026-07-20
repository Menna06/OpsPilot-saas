import random
from datetime import datetime, timedelta

from faker import Faker
from sqlalchemy import text

from app.core.security import get_password_hash
from app.db.database import SessionLocal
from app.models.customer import Customer
from app.models.invoice import Invoice, InvoiceStatus
from app.models.job import Job, JobStatus
from app.models.tenant import Tenant
from app.models.user import User, UserRole

fake = Faker()


def seed_database() -> None:
    """Populate the database with realistic sample data for local development."""

    db = SessionLocal()

    try:
        # Reset application tables while preserving Alembic migration history.
        db.execute(text("TRUNCATE TABLE tenants CASCADE;"))
        db.commit()

        print("Seeding database...")

        tenant1 = Tenant(name="Acme HVAC Solutions")
        tenant2 = Tenant(name="Apex Plumbing Pros")
        db.add_all([tenant1, tenant2])
        db.commit()
        db.refresh(tenant1)
        db.refresh(tenant2)
        print("Created tenants.")

        users = []

        for tenant in (tenant1, tenant2):
            domain = tenant.name.split()[0].lower()

            admin = User(
                email=f"admin@{domain}.com",
                hashed_password=get_password_hash("password123"),
                full_name=f"{tenant.name} Admin",
                role=UserRole.admin,
                tenant_id=tenant.id,
            )

            dispatcher = User(
                email=f"dispatcher@{domain}.com",
                hashed_password=get_password_hash("password123"),
                full_name=f"{tenant.name} Dispatcher",
                role=UserRole.dispatcher,
                tenant_id=tenant.id,
            )

            users.extend([admin, dispatcher])

        db.add_all(users)
        db.commit()
        print("Created users.")

        customers = []

        for tenant in (tenant1, tenant2):
            for _ in range(15):
                customers.append(
                    Customer(
                        tenant_id=tenant.id,
                        name=fake.name(),
                        email=fake.email(),
                        phone=fake.phone_number(),
                        address=fake.address(),
                    )
                )

        db.add_all(customers)
        db.commit()
        print("Created customers.")

        for customer in customers:
            db.refresh(customer)

        jobs = []

        for customer in customers:
            for _ in range(random.randint(1, 3)):
                jobs.append(
                    Job(
                        tenant_id=customer.tenant_id,
                        customer_id=customer.id,
                        title=fake.catch_phrase(),
                        description=fake.text(max_nb_chars=200),
                        status=random.choice(list(JobStatus)),
                        scheduled_time=datetime.now()
                        + timedelta(days=random.randint(-30, 7)),
                    )
                )

        db.add_all(jobs)
        db.commit()
        print("Created jobs.")

        for job in jobs:
            db.refresh(job)

        invoices = []

        for job in jobs:
            if (
                job.status == JobStatus.completed
                and random.random() < 0.8
            ):
                invoices.append(
                    Invoice(
                        tenant_id=job.tenant_id,
                        job_id=job.id,
                        amount=round(random.uniform(100.0, 1500.0), 2),
                        status=random.choice(list(InvoiceStatus)),
                    )
                )

        db.add_all(invoices)
        db.commit()
        print("Created invoices.")

        print("Database seeding completed successfully.")
        print("Demo account: admin@acme.com / password123")

    except Exception as exc:
        db.rollback()
        print(f"Database seeding failed: {exc}")

    finally:
        db.close()


if __name__ == "__main__":
    seed_database()