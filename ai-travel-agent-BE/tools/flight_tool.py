def search_flights(
  from_location: str,
  to_location: str,
  start_date: str,
  passengers: int
) -> dict:
  base_price = 420
  total_price = base_price * passengers

  return {
    "from": from_location,
    "to": to_location,
    "date": start_date,
    "airline": "SkyWays",
    "flight_number": "SW 204",
    "cabin": "Economy",
    "price_per_person": base_price,
    "total_price": total_price,
    "duration": "8h 45m",
    "stops": 1,
  }