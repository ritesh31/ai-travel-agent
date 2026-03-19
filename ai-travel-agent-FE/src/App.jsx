import React, { useState } from 'react'

const API_BASE = import.meta.env.VITE_API_BASE || '' // vite proxy will forward

export default function App() {
  const [form, setForm] = useState({
    passengers: 1,
    from_location: '',
    to_location: '',
    start_date: '',
    end_date: '',
    budget: ''
  })

  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState(null)

  function handleChange(e) {
    const { name, value } = e.target
    setForm(prev => ({ ...prev, [name]: value }))
  }

  async function handleSubmit(e) {
    e.preventDefault()
    setLoading(true)
    setError(null)
    setResult(null)

    const payload = {
      passengers: Number(form.passengers),
      from_location: form.from_location,
      to_location: form.to_location,
      start_date: form.start_date,
      end_date: form.end_date,
      budget: Number(form.budget)
    }

    try {
      const resp = await fetch(`${API_BASE}/plan-trip`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      })

      if (!resp.ok) {
        const text = await resp.text()
        throw new Error(text || resp.statusText)
      }

      const data = await resp.json()
      setResult(data)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="container">
      <h1>AI Travel Agent — Planner</h1>
      <form onSubmit={handleSubmit} className="form">
        <label>Passengers
          <input name="passengers" type="number" min="1" max="20" value={form.passengers} onChange={handleChange} />
        </label>

        <label>From
          <input name="from_location" required value={form.from_location} onChange={handleChange} />
        </label>

        <label>To
          <input name="to_location" required value={form.to_location} onChange={handleChange} />
        </label>

        <label>Start Date
          <input name="start_date" type="date" required value={form.start_date} onChange={handleChange} />
        </label>

        <label>End Date
          <input name="end_date" type="date" required value={form.end_date} onChange={handleChange} />
        </label>

        <label>Budget (USD)
          <input name="budget" type="number" min="1" step="0.01" required value={form.budget} onChange={handleChange} />
        </label>

        <button type="submit" disabled={loading}>{loading ? 'Planning...' : 'Plan Trip'}</button>
      </form>

      {error && <div className="error">Error: {error}</div>}

      {result && (
        <div className="result">
          <h2>Summary</h2>
          <div className="summary">
            {String(result.summary || '')
              .split('\n')
              .map((p, i) => (
                <p key={i}>{p}</p>
              ))}
          </div>

          <h3>Details</h3>
          <div className="cards">
            {result.structured_data?.search_flights && (
              <div className="card">
                <h4>Flights</h4>
                <div className="field"><strong>From:</strong> {result.structured_data.search_flights.from}</div>
                <div className="field"><strong>To:</strong> {result.structured_data.search_flights.to}</div>
                <div className="field"><strong>Date:</strong> {result.structured_data.search_flights.date}</div>
                <div className="field"><strong>Airline:</strong> {result.structured_data.search_flights.airline} ({result.structured_data.search_flights.flight_number})</div>
                <div className="field"><strong>Cabin:</strong> {result.structured_data.search_flights.cabin}</div>
                <div className="field"><strong>Duration:</strong> {result.structured_data.search_flights.duration} — {result.structured_data.search_flights.stops} stop(s)</div>
                <div className="field"><strong>Price / person:</strong> ${result.structured_data.search_flights.price_per_person}</div>
                <div className="field"><strong>Total price:</strong> ${result.structured_data.search_flights.total_price}</div>
              </div>
            )}

            {result.structured_data?.estimate_hotel_cost && (
              <div className="card">
                <h4>Hotel</h4>
                <div className="field"><strong>City:</strong> {result.structured_data.estimate_hotel_cost.city}</div>
                <div className="field"><strong>Hotel:</strong> {result.structured_data.estimate_hotel_cost.hotel_name}</div>
                <div className="field"><strong>Nights:</strong> {result.structured_data.estimate_hotel_cost.nights}</div>
                <div className="field"><strong>Rooms:</strong> {result.structured_data.estimate_hotel_cost.rooms}</div>
                <div className="field"><strong>Price / night / room:</strong> ${result.structured_data.estimate_hotel_cost.price_per_night_per_room}</div>
                <div className="field"><strong>Total price:</strong> ${result.structured_data.estimate_hotel_cost.total_price}</div>
              </div>
            )}

            {result.structured_data?.get_weather && (
              <div className="card">
                <h4>Weather</h4>
                <div className="field"><strong>Summary:</strong> {result.structured_data.get_weather.forecast_summary}</div>
                <div className="field"><strong>Temperature:</strong> {result.structured_data.get_weather.temperature_low_c}°C — {result.structured_data.get_weather.temperature_high_c}°C</div>
                <div className="field"><strong>Advice:</strong> {result.structured_data.get_weather.advice}</div>
              </div>
            )}

            {result.structured_data?.calculate_budget && (
              <div className="card">
                <h4>Budget</h4>
                <div className="field"><strong>Budget:</strong> ${result.structured_data.calculate_budget.budget}</div>
                <div className="field"><strong>Flight total:</strong> ${result.structured_data.calculate_budget.flight_total}</div>
                <div className="field"><strong>Hotel total:</strong> ${result.structured_data.calculate_budget.hotel_total}</div>
                <div className="field"><strong>Estimated total:</strong> ${result.structured_data.calculate_budget.estimated_total}</div>
                <div className="field"><strong>Remaining:</strong> ${result.structured_data.calculate_budget.remaining} — {result.structured_data.calculate_budget.within_budget ? 'Within budget' : 'Over budget'}</div>
              </div>
            )}
          </div>

          <details style={{marginTop:12}}>
            <summary>Raw structured JSON</summary>
            <pre style={{whiteSpace:'pre-wrap'}}>{JSON.stringify(result.structured_data, null, 2)}</pre>
          </details>
        </div>
      )}
    </div>
  )
}
