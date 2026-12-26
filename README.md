# 💊 Pharmacy Database Management System (DBMS)

A robust, full-featured web application for pharmacy inventory management, online medicine browsing, supplier tracking, and customer cart/checkout built with **Flask**, **MySQL**, and **Bootstrap 5**.

---

## 🌟 Key Features

- **Authentication & User Management**:
  - Secure Customer Signup & Login (PBKDF2-SHA256 password hashing).
  - Admin & Customer Role-Based Access Control.
- **Supplier & Inventory Management**:
  - Filter medicines by supplier.
  - Track real-time stock levels (`quantity_in_stock`) and expiration dates.
  - Admin controls for adding new medicines and updating stock.
- **Unified DB-Backed Shopping Cart**:
  - Real-time cart additions, quantity updates, and items removal backed by MySQL `cart` and `cart_items` tables.
  - Live navbar badge count synchronized via AJAX API (`/api/cart/count`).
- **Checkout & Purchasing**:
  - Single-item instant buy (`/buy_single/<medicine_id>`) and multi-item cart checkout (`/buy`).
  - Automated inventory adjustment upon order confirmation with transactional rollback protection.

---

## 🛠️ Tech Stack
- **Backend**: Python 3.11, Flask 3.0.3, Gunicorn 22.0, `mysql-connector-python`, `python-dotenv`
- **Database**: MySQL Server 8.0+
- **Frontend**: HTML5, CSS3 (Modern Responsive UI), JavaScript (Fetch API), FontAwesome 6
- **Containerization**: Docker, Docker Compose

---

## 📂 Project Structure

```text
pharmacy_dbms/
├── back.py                 # Main Flask application, routes, and DB initialization
├── Dockerfile              # Production Docker build configuration (Gunicorn entry point)
├── .env.example            # Sample environment variables configuration
├── requirements.txt        # Python dependencies
├── tables.txt              # Database schema SQL creation script
├── templates/              # Jinja2 HTML templates
│   ├── navbar.html         # Responsive navigation header with cart badge counter
│   ├── index.html          # Landing page with login & registration modals
│   ├── customer_dashboard.html # Supplier selector & quick medicine portal
│   ├── medicines.html      # Medicine catalog & search table
│   ├── cart.html           # Interactive shopping cart view
│   ├── buy.html            # Multi-item order confirmation & checkout
│   └── buy_single.html     # Single-item instant checkout page
└── README.md               # Project documentation
```

---

## ⚙️ Environment & Setup Instructions

### Prerequisites
- Python 3.10+
- MySQL Server 8.0+ running locally or in Docker

### 1. Clone & Setup Virtual Environment

```bash
cd pharmacy_dbms
python -m venv venv

# On Windows:
venv\Scripts\activate

# On Linux/macOS:
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Environment Variables Configuration

Copy `.env.example` to `.env` and fill in your MySQL database credentials:

```bash
cp .env.example .env
```

Example `.env`:
```env
SECRET_KEY=super_secret_pharmacy_key_12345
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=pharmacy_db
DB_PORT=3306
```

### 4. Database Setup

Ensure MySQL is running and the database exists:

```sql
CREATE DATABASE IF NOT EXISTS pharmacy_db;
```

Optionally populate initial sample data using `tables.txt`:

```bash
mysql -u root -p pharmacy_db < tables.txt
```

*Note: The application automatically initializes necessary tables (`customer`, `medicine`, `supplier`, `cart`, `cart_items`, `purchases`) and default admin credentials upon startup.*

---

## 🚀 Running the Application

### Development Mode

```bash
python back.py
```
Access the application at [http://localhost:5000](http://localhost:5000).

Default Admin Credentials:
- **Email**: `admin@pharmacy.com`
- **Password**: `admin123`

### Production / Local Multi-Container Setup (Docker Compose)

The repository includes a ready-to-use `docker-compose.yml` that automatically provisions both the MySQL 8.0 database (initialized with `tables.txt`) and the Flask application:

```bash
docker-compose up --build -d
```
Access the application at [http://localhost:5000](http://localhost:5000).

### Reverse proxy deployments

The application supports a URL prefix supplied by a trusted reverse proxy through
`X-Forwarded-Prefix`. Configure the gateway to set or overwrite this header; the
Flask app trusts one proxy for the prefix. Without the header, URLs remain rooted
at `/` for local development and direct deployments.

---

## 📌 API & Route Overview

| Route | Method | Description | Access |
|---|---|---|---|
| `/` | `GET` | Home / Landing page | Public |
| `/login` | `POST` | User authentication | Public |
| `/signup` | `POST` | Customer registration | Public |
| `/logout` | `GET`, `POST` | Clear session & logout | User |
| `/customer_dashboard` | `GET` | Supplier overview portal | Customer |
| `/medicines` | `GET`, `POST` | Fetch or add medicines | Customer / Admin |
| `/cart` | `GET` | View current customer's cart | Customer |
| `/cart/add` | `POST` | Add medicine to cart | Customer |
| `/update_cart_item` | `POST` | Modify item quantity in cart | Customer |
| `/api/cart/count` | `GET` | JSON endpoint for live badge count | Customer |
| `/checkout` | `GET` | Checkout redirect validator | Customer |
| `/buy` | `GET` | Cart checkout review | Customer |
| `/confirm_order` | `POST` | Process cart order & deduct stock | Customer |
| `/buy_single/<id>` | `GET` | Direct single-item purchase | Customer |
| `/confirm_single_order` | `POST` | Process single-item purchase | Customer |

---

## 📝 License

This project is licensed under the MIT License.
