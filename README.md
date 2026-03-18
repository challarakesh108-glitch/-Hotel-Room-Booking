# 🏨 FastAPI Hotel Room Booking System

## 📌 Project Overview

The **Hotel Room Booking System** is a backend application developed using **FastAPI** that simulates real-world hotel booking operations.

This project demonstrates how modern backend systems work by allowing users to manage rooms, create bookings, and perform complete booking workflows such as check-in and check-out.

It is designed as part of a FastAPI internship to showcase API development skills, system design, and real-world backend logic.

---

## 🎯 Objectives

The main goals of this project are:

* Build RESTful APIs using FastAPI
* Implement CRUD operations
* Apply Pydantic for request validation
* Design multi-step workflows
* Implement search, sorting, and pagination
* Test APIs using Swagger UI

---

## 🚀 Key Features

### 🔹 1. Basic APIs

* Home endpoint (`/`)
* Retrieve all rooms (`/rooms`)
* Retrieve room by ID (`/rooms/{room_id}`)
* Count total rooms (`/rooms/count`)

---

### 🔹 2. Room Management (CRUD Operations)

* Add a new room (`POST /rooms`)
* Update room details (`PUT /rooms/{room_id}`)
* Delete a room (`DELETE /rooms/{room_id}`)

---

### 🔹 3. Booking Management

* Create a booking (`POST /bookings`)
* Retrieve all bookings (`GET /bookings`)
* Retrieve booking by ID (`GET /bookings/{id}`)
* Count total bookings (`GET /bookings/count`)

---

### 🔹 4. Multi-Step Workflow (Core Feature)

This project implements a real-world hotel booking workflow:

1. **Room Booking**
2. **Check-in Process**
3. **Check-out Process**

#### Workflow Endpoints:

* `/bookings`
* `/checkin/{booking_id}`
* `/checkout/{booking_id}`

#### Workflow Logic:

* Booking → Room becomes unavailable
* Check-in → Status changes to *checked-in*
* Check-out → Status changes to *completed* and room becomes available

---

### 🔹 5. Advanced API Features

#### 🔍 Search Functionality

Search rooms by type:

```
/rooms/search?type=Deluxe
```

#### ↕ Sorting

Sort rooms based on price:

```
/rooms?sort_by=price
```

#### 📄 Pagination

Paginate room results:

```
/rooms?page=1&limit=5
```

#### 🔗 Combined Browsing

Combine search, sorting, and pagination:

```
/rooms/browse?type=Deluxe&sort=price&page=1
```

---

### 🔹 6. Additional APIs

* Get available rooms (`/available-rooms`)
* Filter bookings by customer name (`/bookings/customer?name=Rahul`)

---

## 🧠 Technologies Used

* Python
* FastAPI
* Uvicorn
* Pydantic

---

## 📂 Project Structure

```
fastapi-hotel-booking/
│
├── main.py              # Main FastAPI application
├── requirements.txt    # Project dependencies
├── README.md           # Documentation
└── screenshots/        # Swagger API screenshots (Q1–Q20)
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```
git clone https://github.com/your-username/fastapi-hotel-booking.git
cd fastapi-hotel-booking
```

---

### 2️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

### 3️⃣ Run the Application

```
uvicorn main:app --reload
```

---

### 4️⃣ Access Swagger UI

```
http://127.0.0.1:8000/docs
```

Swagger UI allows you to test all APIs interactively.

---

## 📸 API Testing & Screenshots

All APIs are tested using Swagger UI.

Screenshots for each endpoint (Q1–Q20) are stored in the `screenshots/` folder as required by the project guidelines.

Example screenshot names:

* Q1_home.png
* Q2_get_rooms.png
* Q3_get_room_by_id.png
* ...
* Q20_combined_browse.png

---

## 📊 Sample Data

### Example Room

```json
{
  "id": 1,
  "type": "Deluxe",
  "price": 2500,
  "available": true
}
```

### Example Booking

```json
{
  "id": 1,
  "room_id": 1,
  "customer_name": "Rahul",
  "nights": 2,
  "status": "booked"
}
```

---

## ⚠️ Important Implementation Notes

* All routes follow correct FastAPI routing order
* Fixed routes are defined before dynamic routes
* Proper error handling is implemented (404, 400)
* Pydantic models are used for validation
* In-memory storage is used instead of a database
* Helper functions are used for cleaner logic

---

## 🎯 Learning Outcomes

Through this project, I gained hands-on experience in:

* Designing RESTful APIs
* Implementing CRUD operations
* Building real-world backend workflows
* Using query parameters effectively
* Writing clean and modular Python code
* Testing APIs using Swagger UI

---

## 🙌 Acknowledgment

This project was completed as part of FastAPI internship training.

Special thanks to **Innomatics Research Labs** for their support, guidance, and structured learning approach.

---

## 👨‍💻 Author

RAKESH CHALLA
