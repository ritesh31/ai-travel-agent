def get_weather(city: str, start_date: str, end_date: str) -> dict:
  return {
    "city": city,
    "forecast_summary": "Pleasant overall with mild evenings.",
    "temperature_low_c": 18,
    "temperature_high_c": 26,
    "advice": "Carry a light jacket and comfortable walking shoes."
  }