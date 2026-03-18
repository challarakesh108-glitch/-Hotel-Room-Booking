from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from typing import Optional, List
import math

app = FastAPI(title="Hotel Room Booking API")

# ---------------- DATA ----------------
rooms = [
    {"id": 1, "room_number": "101", "type": "Single", "price_per_night": 1500, "floor": 1, "is_available": True},
    {"id": 2, "room_number": "102", "type": "Double", "price_per_night": 2000, "floor": 1, "is_available": True},
    {"id": 3, "room_number": "201", "type": "Deluxe", "price_per_night": 3000, "floor": 2, "is_available": True},
    {"id": 4, "room_number": "202", "type": "Suite", "price_per_night": 4000, "floor": 2, "is_available": True},
    {"id": 5, "room_number": "301", "type": "Single", "price_per_night": 1600, "floor": 3, "is_available": True},
    {"id": 6, "room_number": "302", "type": "Deluxe", "price_per_night": 3200, "floor": 3, "is_available": True}
]
bookings = []
booking_counter = 1

# ---------------- MODELS ----------------
class Room(BaseModel):
    room_number: str = Field(..., min_length=1)
    type: str = Field(..., min_length=2)
    price_per_night: int = Field(..., gt=0)
    floor: int = Field(..., gt=0)
    is_available: bool = True

class BookingRequest(BaseModel):
    guest_name: str = Field(..., min_length=2)
    room_id: int = Field(..., gt=0)
    nights: int = Field(..., gt=0, le=30)
    phone: str = Field(..., min_length=10)
    meal_plan: str = "none"
    early_checkout: bool = False

# ---------------- HELPERS ----------------
def find_room(room_id: int):
    for room in rooms:
        if room["id"] == room_id:
            return room
    return None

def calculate_stay_cost(price_per_night: int, nights: int, meal_plan: str = "none", early_checkout: bool = False):
    cost = price_per_night * nights
    if meal_plan.lower() == "breakfast":
        cost += 500 * nights
    elif meal_plan.lower() == "all-inclusive":
        cost += 1200 * nights
    discount = 0
    if early_checkout:
        discount = 0.1 * cost
        cost -= discount
    return cost, discount

def filter_rooms_logic(type: Optional[str] = None, max_price: Optional[int] = None,
                       floor: Optional[int] = None, is_available: Optional[bool] = None):
    result = []
    for r in rooms:
        if type is not None and type.lower() not in r["type"].lower():
            continue
        if max_price is not None and r["price_per_night"] > max_price:
            continue
        if floor is not None and r["floor"] != floor:
            continue
        if is_available is not None and r["is_available"] != is_available:
            continue
        result.append(r)
    return result

# ---------------- DAY 1 — BEGINNER ----------------
@app.get("/")
def home():
    return {"message": "Welcome to Grand Stay Hotel"}

@app.get("/rooms")
def get_rooms():
    total = len(rooms)
    available_count = len([r for r in rooms if r["is_available"]])
    return {"rooms": rooms, "total": total, "available_count": available_count}

@app.get("/rooms/summary")
def rooms_summary():
    total = len(rooms)
    available_count = len([r for r in rooms if r["is_available"]])
    occupied_count = total - available_count
    prices = [r["price_per_night"] for r in rooms]
    breakdown = {}
    for r in rooms:
        breakdown[r["type"]] = breakdown.get(r["type"], 0) + 1
    return {
        "total_rooms": total,
        "available_count": available_count,
        "occupied_count": occupied_count,
        "cheapest_room_price": min(prices),
        "most_expensive_room_price": max(prices),
        "breakdown_by_type": breakdown
    }

@app.get("/bookings")
def get_bookings():
    return {"bookings": bookings, "total_bookings": len(bookings)}

# ---------------- DAY 2–3 — EASY ----------------
@app.post("/bookings")
def create_booking(req: BookingRequest):
    global booking_counter
    room = find_room(req.room_id)
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    if not room["is_available"]:
        raise HTTPException(status_code=400, detail="Room currently unavailable")
    total_cost, discount = calculate_stay_cost(room["price_per_night"], req.nights,
                                               req.meal_plan, req.early_checkout)
    booking = {
        "booking_id": booking_counter,
        "guest_name": req.guest_name,
        "room": room,
        "nights": req.nights,
        "meal_plan": req.meal_plan,
        "early_checkout": req.early_checkout,
        "discount": discount,
        "total_cost": total_cost,
        "status": "confirmed"
    }
    bookings.append(booking)
    room["is_available"] = False
    booking_counter += 1
    return booking

@app.get("/rooms/filter")
def filter_rooms(type: Optional[str] = None, max_price: Optional[int] = None,
                 floor: Optional[int] = None, is_available: Optional[bool] = None):
    filtered = filter_rooms_logic(type, max_price, floor, is_available)
    return {"count": len(filtered), "rooms": filtered}

# ---------------- DAY 4 — CRUD ----------------
@app.post("/rooms", status_code=201)
def add_room(new_room: Room):
    if any(r["room_number"] == new_room.room_number for r in rooms):
        raise HTTPException(status_code=400, detail="Room number already exists")
    room_id = max([r["id"] for r in rooms]) + 1 if rooms else 1
    room_dict = new_room.dict()
    room_dict["id"] = room_id
    rooms.append(room_dict)
    return room_dict

@app.put("/rooms/{room_id}")
def update_room(room_id: int, price_per_night: Optional[int] = None, is_available: Optional[bool] = None):
    room = find_room(room_id)
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    if price_per_night is not None:
        room["price_per_night"] = price_per_night
    if is_available is not None:
        room["is_available"] = is_available
    return room

@app.delete("/rooms/{room_id}")
def delete_room(room_id: int):
    room = find_room(room_id)
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    if not room["is_available"]:
        raise HTTPException(status_code=400, detail="Cannot delete occupied room")
    rooms.remove(room)
    return {"message": "Room deleted successfully"}

# ---------------- DAY 5 — WORKFLOW ----------------
@app.post("/checkin/{booking_id}")
def checkin(booking_id: int):
    booking = next((b for b in bookings if b["booking_id"] == booking_id), None)
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    booking["status"] = "checked_in"
    return booking

@app.post("/checkout/{booking_id}")
def checkout(booking_id: int):
    booking = next((b for b in bookings if b["booking_id"] == booking_id), None)
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    booking["status"] = "checked_out"
    room = find_room(booking["room"]["id"])
    if room:
        room["is_available"] = True
    return booking

@app.get("/bookings/active")
def active_bookings():
    return [b for b in bookings if b["status"] in ("confirmed", "checked_in")]

# ---------------- DAY 6 — HARD ----------------
# Search rooms by keyword
@app.get("/rooms/search")
def search_rooms(keyword: str):
    matches = [r for r in rooms if keyword.lower() in r["room_number"].lower() or keyword.lower() in r["type"].lower()]
    if not matches:
        return {"message": f"No rooms found matching '{keyword}'"}
    return {"total_found": len(matches), "matches": matches}

# Sort rooms
@app.get("/rooms/sort")
def sort_rooms(sort_by: str = "price_per_night", order: str = "asc"):
    valid_sort = ["price_per_night", "floor", "type"]
    if sort_by not in valid_sort:
        raise HTTPException(status_code=400, detail=f"Invalid sort_by: {sort_by}")
    if order not in ("asc", "desc"):
        raise HTTPException(status_code=400, detail=f"Invalid order: {order}")
    reverse = True if order == "desc" else False
    return sorted(rooms, key=lambda r: r[sort_by], reverse=reverse)

# Pagination
@app.get("/rooms/page")
def paginate_rooms(page: int = 1, limit: int = 2):
    total = len(rooms)
    total_pages = math.ceil(total / limit)
    start = (page - 1) * limit
    end = start + limit
    return {"page": page, "total_pages": total_pages, "total_rooms": total, "rooms": rooms[start:end]}

# Bookings search
@app.get("/bookings/search")
def search_bookings(guest_name: str):
    matches = [b for b in bookings if guest_name.lower() in b["guest_name"].lower()]
    return {"total_found": len(matches), "matches": matches}

# Bookings sort
@app.get("/bookings/sort")
def sort_bookings(by: str = "total_cost", order: str = "asc"):
    valid_sort = ["total_cost", "nights"]
    if by not in valid_sort:
        raise HTTPException(status_code=400, detail=f"Invalid sort field: {by}")
    reverse = True if order == "desc" else False
    return sorted(bookings, key=lambda b: b[by], reverse=reverse)

# Combined browse
@app.get("/rooms/browse")
def browse_rooms(keyword: Optional[str] = None,
                 sort_by: str = "price_per_night",
                 order: str = "asc",
                 page: int = 1,
                 limit: int = 3):
    # Step 1: search
    result = rooms
    if keyword:
        result = [r for r in result if keyword.lower() in r["room_number"].lower() or keyword.lower() in r["type"].lower()]
    # Step 2: sort
    valid_sort = ["price_per_night", "floor", "type"]
    if sort_by not in valid_sort:
        raise HTTPException(status_code=400, detail=f"Invalid sort_by: {sort_by}")
    reverse = True if order == "desc" else False
    result = sorted(result, key=lambda r: r[sort_by], reverse=reverse)
    # Step 3: paginate
    total = len(result)
    total_pages = math.ceil(total / limit)
    start = (page - 1) * limit
    end = start + limit
    return {
        "page": page,
        "total_pages": total_pages,
        "total_rooms": total,
        "rooms": result[start:end]
    }
