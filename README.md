<div align="center">

# 🚀 Scalable Task Management API
### Backend Developer Assignment for Primetrade.ai

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com)
[![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)

---

**A high-performance, containerized REST API designed for scalability and secure task management.**
*Built with FastAPI, PostgreSQL, and Docker.*

</div>

---

## 🛠️ Tech Stack & Architecture
* **Backend Framework:** FastAPI (Python 3.11)
* **Database:** PostgreSQL with SQLAlchemy ORM
* **Auth:** JWT (JSON Web Tokens) with OAuth2 Password Flow
* **Migrations:** Alembic for version-controlled schema
* **Containerization:** Docker & Docker Compose

---

## 📈 Scalability Note
To address the core evaluation criteria, this project implements:
1. **Stateless Authentication:** Utilizing JWTs allows the application to scale horizontally across multiple instances without needing shared session storage.
2. **Modular Routing:** Independent routers for `Auth`, `Users`, and `Tasks` facilitate a future transition to microservices.
3. **Optimized Database Layer:** Leveraging SQLAlchemy's dependency injection for efficient connection pooling.

---

## 🚦 Getting Started

### Prerequisites
* Docker and Docker Compose installed

### Setup Instructions
1. **Build and start the containers:**
   ```bash
   docker-compose up --build -d

2. **Initialize Database:**
   ```bash
   docker-compose exec api alembic upgrade head

3. **Access the Application**
  ```
  Frontend UI: http://localhost:8000/
  API Documentation: http://localhost:8000/docs
  ```

---

## 👨‍💻 Author
**Ojas Bansal**

* **Experience**: Core Team Lead for the **Under 25 Summit**, managing events for 700+ attendees.
* **Hackathons**: Runner-up in **Smart India Hackathon 2024** and Lead Developer for **CampusKonnect** at CodeX 2.0.
* **Technical Focus**: Specialized in **Python (FastAPI/Django)** and currently exploring **DevOps**.

---
