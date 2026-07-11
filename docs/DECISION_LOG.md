# OpsPilot - Architectural Decision Log

This document records the major architectural decisions made during the development of OpsPilot.

## 1. Multi-Tenancy Architecture
**Date:** July 2026
**Status:** Accepted
**Decision:** We implemented a logical data separation multi-tenancy model using a single shared PostgreSQL database. Every table (except `Tenants` and `Users`) has a `tenant_id` foreign key.
**Rationale:** It is the most cost-effective and easiest to maintain for an early-stage SaaS. To guarantee security and prevent data leakage, we **do not** accept `tenant_id` in API payloads for creating resources. Instead, we extract the `tenant_id` cryptographically from the user's JWT token via the `get_current_user` FastAPI dependency. This makes tenant spoofing impossible.

## 2. Dependency Management
**Date:** July 2026
**Status:** Accepted
**Decision:** We chose standard Python `venv` with a `requirements.txt` file over more complex tools like Poetry or Pipenv.
**Rationale:** For an educational and rapidly iterating project, `venv` + `pip` provides the lowest barrier to entry and the most straightforward debugging experience. It avoids the steep learning curve of alternative package managers while still providing complete environment isolation.

## 3. Design Patterns & Frameworks
**Date:** July 2026
**Status:** Accepted
**Decision:** 
- **Framework:** FastAPI was chosen for the backend due to its native asynchronous support, auto-generated Swagger UI docs, and tight integration with Pydantic.
- **Dependency Injection:** We heavily rely on FastAPI's `Depends()` for database session management (`get_db`) and security (`get_current_user`).
- **Layered Architecture:** We separated concerns into distinct layers:
  - **Models (Layer 2):** SQLAlchemy ORM blueprints.
  - **Schemas (Layer 3):** Pydantic validators ("The Bouncers") for incoming and outgoing data.
  - **Routes (Layer 4):** FastAPI endpoints ("The Waiters") that handle HTTP logic and use Dependency Injection to enforce security and inject the database connection.
