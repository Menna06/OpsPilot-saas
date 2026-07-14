import os
import random
from datetime import datetime, timedelta
from faker import Faker

# Setup environment to load the app modules
os.environ["DATABASE_URL"] = "postgresql://opspilot_user:securepassword@localhost:5432/opspilot"

from app.db.database import SessionLocal, engine, Base
from app.models.tenant import Tenant
from app.models.user import User, UserRole
from app.models.customer import Customer
from app.models.job import Job, JobStatus
from app.models.invoice import Invoice, InvoiceStatus
from app.core.security import get_password_hash

fake = Faker()

def seed_database():
    # Ensure tables exist
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        print("Seeding database...")
        
        # 1. Create Tenants
        tenant1 = Tenant(name="Acme HVAC Solutions", subdomain="acmehvac")
        tenant2 = Tenant(name="Apex Plumbing Pros", subdomain="apexplumbing")
        db.add_all([tenant1, tenant2])
        db.commit()
        db.refresh(tenant1)
        db.refresh(tenant2)
        print("Created Tenants.")

        # 2. Create Users
        users = []
        for tenant in [tenant1, tenant2]:
            admin = User(
                email=f"admin@{tenant.subdomain}.com",
                hashed_password=get_password_hash("password123"),
                full_name=f"{tenant.name} Admin",
                role=UserRole.admin,
                tenant_id=tenant.id
            )
            dispatcher = User(
                email=f"dispatcher@{tenant.subdomain}.com",
                hashed_password=get_password_hash("password123"),
                full_name=f"{tenant.name} Dispatcher",
                role=UserRole.dispatcher,
                tenant_id=tenant.id
            )
            users.extend([admin, dispatcher])
        db.add_all(users)
        db.commit()
        print("Created Users.")

        # 3. Create Customers
        customers = []
        for tenant in [tenant1, tenant2]:
            for _ in range(15):
                customer = Customer(
                    tenant_id=tenant.id,
                    first_name=fake.first_name(),
                    last_name=fake.last_name(),
                    email=fake.email(),
                    phone_number=fake.phone_number(),
                    address=fake.street_address(),
                    city=fake.city(),
                    state=fake.state_abbr(),
                    zip_code=fake.zipcode()
                )
                customers.append(customer)
        db.add_all(customers)
        db.commit()
        print("Created Customers.")

        # Refresh customers to get their IDs
        for c in customers:
            db.refresh(c)

        # 4. Create Jobs
        jobs = []
        for customer in customers:
            # Create 1-3 jobs per customer
            num_jobs = random.randint(1, 3)
            for _ in range(num_jobs):
                status = random.choice(list(JobStatus))
                
                # Random schedule in the past month or next week
                scheduled_date = datetime.now() + timedelta(days=random.randint(-30, 7))
                
                job = Job(
                    tenant_id=customer.tenant_id,
                    customer_id=customer.id,
                    title=fake.catch_phrase(),
                    description=fake.text(max_nb_chars=200),
                    status=status,
                    scheduled_time=scheduled_date
                )
                jobs.append(job)
        db.add_all(jobs)
        db.commit()
        print("Created Jobs.")
        
        for j in jobs:
            db.refresh(j)

        # 5. Create Invoices for completed jobs
        invoices = []
        for job in jobs:
            if job.status == JobStatus.completed:
                # 80% chance of invoice
                if random.random() < 0.8:
                    invoice = Invoice(
                        tenant_id=job.tenant_id,
                        job_id=job.id,
                        amount=round(random.uniform(100.0, 1500.0), 2),
                        status=random.choice(list(InvoiceStatus))
                    )
                    invoices.append(invoice)
        db.add_all(invoices)
        db.commit()
        print("Created Invoices.")
        
        print("Seeding completed successfully!")
        print("You can log in with: admin@acmehvac.com / password123")
        
    except Exception as e:
        db.rollback()
        print(f"Error seeding database: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
