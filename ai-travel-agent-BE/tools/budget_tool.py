def calculate_budget(
  budget: float,
  flight_total: float,
  hotel_total: float
) -> dict:
  estimated_total = flight_total + hotel_total
  remaining = budget - estimated_total

  return {
    "budget": budget,
    "flight_total": flight_total,
    "hotel_total": hotel_total,
    "estimated_total": estimated_total,
    "remaining": remaining,
    "within_budget": remaining >= 0
  }