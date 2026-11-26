import { useState } from "react";
import useApi from "../hooks/useApi";
import WeatherChart from "./WeatherChart";

function Weather() {
  const [input, setInput] = useState("Pune");
  const [city, setCity] = useState("Pune");

  const { data: weather, loading, error } = useApi("/weather", { city });

  const search = () => {
    const value = input.trim();
    if (value) setCity(value);
  };

  return (
    <div className="card">
      <h2>🌦 Weather</h2>

      <div className="search-row">
        <input
          type="text"
          placeholder="Enter city"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter") search();
          }}
        />
        <button className="primary-btn" onClick={search} disabled={loading}>
          {loading ? "Loading..." : "Search"}
        </button>
      </div>

      {loading ? (
        <p className="loading-state">Fetching latest weather...</p>
      ) : error ? (
        <p className="empty-state">{error}</p>
      ) : (
        weather && (
          <>
            <div className="weather-info">
              <h1>{weather.temperature}°C</h1>
              <h3>{weather.city}</h3>
              <p>{weather.condition}</p>
              <p>Humidity: {weather.humidity}%</p>
              <p>Wind: {weather.wind_speed} m/s</p>
            </div>

            <WeatherChart city={city} />
          </>
        )
      )}
    </div>
  );
}

export default Weather;
