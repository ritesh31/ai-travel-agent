import json
from openai import OpenAI
from config import OPENAI_API_KEY, MODEL_NAME

from tools.flight_tool import search_flights
from tools.hotel_tool import estimate_hotel_cost
from tools.weather_tool import get_weather
from tools.budget_tool import calculate_budget

client = OpenAI(api_key=OPENAI_API_KEY)

TOOLS = [
  {
    "type": "function",
    "name": "search_flights",
    "description": "Search flight options for a trip.",
    "parameters": {
      "type": "object",
      "properties": {
        "from_location": {"type": "string"},
        "to_location": {"type": "string"},
        "start_date": {"type": "string"},
        "passengers": {"type": "integer"}
      },
      "required": ["from_location", "to_location", "start_date", "passengers"],
      "additionalProperties": False
    }
  },
  {
    "type": "function",
    "name": "estimate_hotel_cost",
    "description": "Estimate hotel stay cost for a trip.",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {"type": "string"},
        "start_date": {"type": "string"},
        "end_date": {"type": "string"},
        "passengers": {"type": "integer"}
      },
      "required": ["city", "start_date", "end_date", "passengers"],
      "additionalProperties": False
    }
  },
  {
    "type": "function",
    "name": "get_weather",
    "description": "Get destination weather forecast details for travel dates.",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {"type": "string"},
        "start_date": {"type": "string"},
        "end_date": {"type": "string"}
      },
      "required": ["city", "start_date", "end_date"],
      "additionalProperties": False
    }
  },
  {
    "type": "function",
    "name": "calculate_budget",
    "description": "Calculate whether the estimated trip is within the user's budget.",
    "parameters": {
      "type": "object",
      "properties": {
        "budget": {"type": "number"},
        "flight_total": {"type": "number"},
        "hotel_total": {"type": "number"}
      },
      "required": ["budget", "flight_total", "hotel_total"],
      "additionalProperties": False
    }
  }
]

TOOL_MAP = {
  "search_flights": search_flights,
  "estimate_hotel_cost": estimate_hotel_cost,
  "get_weather": get_weather,
  "calculate_budget": calculate_budget,
}

def _build_user_prompt(trip) -> str:
  return f"""
    Plan a complete trip using the available tools.

    User details:
    - Passengers: {trip.passengers}
    - From: {trip.from_location}
    - To: {trip.to_location}
    - Start date: {trip.start_date}
    - End date: {trip.end_date}
    - Budget: {trip.budget}

    Instructions:
    1. Use tools to gather flight, hotel, weather, and budget information.
    2. Prefer using all required tools before giving a final answer.
    3. Return a helpful final summary and also include a structured JSON block at the end.
  """

def run_travel_agent(trip):
  response = client.responses.create(
    model=MODEL_NAME,
    input=_build_user_prompt(trip),
    tools=TOOLS,
  )

  collected_tool_results = {}

  while True:
    function_calls = [
      item for item in response.output
      if item.type == "function_call"
    ]

    if not function_calls:
      # Final model message
      final_text = response.output_text
      return {
        "summary": final_text,
        "structured_data": collected_tool_results,
      }

    tool_outputs = []

    for call in function_calls:
      tool_name = call.name
      tool_args = json.loads(call.arguments)

      if tool_name not in TOOL_MAP:
        raise ValueError(f"Unknown tool requested: {tool_name}")

      result = TOOL_MAP[tool_name](**tool_args)
      collected_tool_results[tool_name] = result

      # helpful chaining for budget tool if model did not calculate it yet
      if tool_name == "search_flights":
        collected_tool_results["flight_total"] = result["total_price"]

      if tool_name == "estimate_hotel_cost":
        collected_tool_results["hotel_total"] = result["total_price"]

      tool_outputs.append({
        "type": "function_call_output",
        "call_id": call.call_id,
        "output": json.dumps(result),
      })

    response = client.responses.create(
      model=MODEL_NAME,
      previous_response_id=response.id,
      input=tool_outputs,
      tools=TOOLS,
    )