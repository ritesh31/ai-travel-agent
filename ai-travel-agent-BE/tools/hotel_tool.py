from datetime import datetime

def estimate_hotel_cost(city: str, start_date: str, end_date: str, passengers: int) -> dict:
  start = datetime.fromisoformat(start_date)
  end = datetime.fromisoformat(end_date)
  nights = (end - start).days or 1

  rooms = 1 if passengers <= 2 else 2
  price_per_night = 160
  total_price = nights * rooms * price_per_night

  return {
    "city": city,
    "hotel_name": "Central Stay Hotel",
    "nights": nights,
    "rooms": rooms,
    "price_per_night_per_room": price_per_night,
    "total_price": total_price,
  }