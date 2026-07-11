# Product Requirements Document (PRD): OpsPilot

## 1. Product Overview
OpsPilot is a Multi-Tenant Field Service Management (FSM) SaaS application designed for HVAC, plumbing, and electrical businesses. It allows dispatchers to manage technicians, customers, and jobs efficiently from a single dashboard.

## 2. Target Audience
- **Administrators/Owners:** Need to oversee the entire business, view reports, and manage billing.
- **Dispatchers:** Need to create jobs, assign technicians, and communicate with customers.
- **Technicians:** Need to see their schedule, update job statuses, and view customer details on the go.

## 3. Core Features (MVP)
- **Multi-Tenant Authentication:** Secure login and registration ensuring companies cannot access each other's data.
- **Customer Management:** A CRM to track customer details and job history.
- **Job Scheduling & Dispatch:** Creating jobs and assigning them to technicians.
- **Invoicing & Payments:** Generating invoices for completed jobs (Future Phase).

---

## 4. Architecture & Implementation Status (Living Document)

*Note: A PRD traditionally defines WHAT we are building before we build it. However, we are also using this section as a living "Walkthrough" to document HOW we are building it as we progress.*

### Phase 1: Backend Foundation (Completed)
We have successfully completed all the fundamental layers of the OpsPilot backend architecture! We built a highly secure, multi-tenant API from scratch using Python.

#### What We Built
- **Infrastructure:** Initialized a modern Python Virtual Environment and configured Docker Compose for our PostgreSQL database.
- **Database Models (SQLAlchemy):** Created blueprints for `Tenants`, `Users`, `Customers`, and `Jobs` with proper foreign keys.
- **Pydantic Schemas:** Wrote strict schemas to validate incoming JSON payloads and strip sensitive data from outgoing responses.
- **API Routes:** Built secure endpoints for Authentication, Customers, and Jobs. 
- **Security:** Implemented JWT authentication and Multi-Tenant Data Isolation.

#### Integration Testing
We ran an automated script (`integration_test.py`) that successfully validated:
1. Tenant & Admin Registration
2. JWT Token Generation
3. Customer Creation & Multi-Tenant Retrieval
4. Job Creation
5. Bouncer (401 Unauthorized) Rejection of unauthenticated requests.
