# 🏬 DE-Store: Distributed Store Management System

DE-Store is a distributed retail store management system designed using **Service-Oriented Architecture (SOA)** principles.  
The project demonstrates how enterprise systems can be built using **loosely coupled microservices**, enabling scalability, flexibility, and seamless integration across multiple branches.

---

## 📌 Overview

Modern retail businesses operate across multiple locations and require systems that support:

- Real-time data synchronization
- Distributed operations
- Scalability and flexibility
- Integration with external services

DE-Store addresses these challenges by implementing a **microservice-based architecture** where each business function is handled independently.

---

## 🏗️ Architecture

The system is designed using **Service-Oriented Architecture (SOA)** with a microservice approach.

### Key Components:

- **Frontend (Web UI)**  
  Built using HTML, CSS, JavaScript (Bootstrap)

- **API Gateway (Flask)**  
  Central entry point that routes requests to services

- **Microservices**
  - Price Service
  - Inventory Service
  - Finance Service (integrates external API)
  - Reporting Service
  - Loyalty Service

- **Database**
  - SQLite / MySQL (via SQLAlchemy)

- **Communication**
  - REST APIs (HTTP + JSON)

---

## ⚙️ Features

- 📦 Inventory management with stock monitoring
- 💰 Price control and discount management
- 🧾 Finance approval system (external API simulation)
- 🎁 Loyalty program for customers
- 📊 Performance and sales reporting
- 🔗 API Gateway for centralized routing

---

Endpoint	Description
/api/price/update	Update product prices
/api/inventory/check	Check stock levels
/api/finance/approve	Finance approval simulation
/api/report/performance	Generate reports

---

## 🛠️ Tech Stack

### Frontend
- HTML5
- CSS3
- JavaScript
- Bootstrap

### Backend
- Python (Flask / FastAPI)

### Database
- SQLite / MySQL

### Architecture
- Service-Oriented Architecture (SOA)
- Microservices design pattern
- RESTful APIs

---


---

## ▶️ How to Run the Project

### 1. Clone the Repository
cd SA-CW

### 2. Create Vitrual Environment
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate  # Mac/Linux

### 3. Install Dependencies
pip install -r requirements.txt

### 4. Run Services

Start each service (in separate terminals): -

python services/price_service/app.py
python services/inventory_service/app.py
python services/finance_service/app.py
python services/reporting_service/app.py

### 5. Run API Gateway
python api-gateway/app.py

### 6. Open Frontend
Open index.html in your browser or use Live Server.
