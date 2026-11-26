import {
  CartesianGrid,
  Legend,
  Line,
  LineChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import useApi from "../hooks/useApi";

function WeatherChart({ city }) {
  const { data, loading, error } = useApi("/weather/forecast", { city });

  if (loading) return <p className="loading-state">Loading forecast...</p>;
  if (error || !data?.length) return <p className="empty-state">Forecast unavailable</p>;

  return (
    <div className="chart-wrapper">
      <h4>5-day forecast (°C)</h4>

      <ResponsiveContainer width="100%" height={220}>
        <LineChart data={data} margin={{ top: 8, right: 12, left: -12, bottom: 0 }}>
          <CartesianGrid strokeDasharray="3 3" stroke="rgba(148, 163, 184, 0.2)" />
          <XAxis dataKey="day" tick={{ fill: "#94a3b8", fontSize: 12 }} />
          <YAxis tick={{ fill: "#94a3b8", fontSize: 12 }} unit="°" />
          <Tooltip
            contentStyle={{
              background: "#0f172a",
              border: "1px solid rgba(148, 163, 184, 0.3)",
              borderRadius: 8,
            }}
          />
          <Legend />
          <Line type="monotone" dataKey="temp_max" name="High" stroke="#f97316" strokeWidth={2} />
          <Line type="monotone" dataKey="temp_min" name="Low" stroke="#38bdf8" strokeWidth={2} />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}

export default WeatherChart;
