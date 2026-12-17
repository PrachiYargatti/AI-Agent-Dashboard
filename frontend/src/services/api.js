import axios from "axios";

const api = axios.create({
  baseURL:
    import.meta.env.VITE_API_URL ||
    "https://ai-agent-dashboard-api-ghad.onrender.com",
  // Generous timeout: free-tier hosting can take a while to wake up.
  timeout: 120000,
});

/** Turn an Axios error into a message that is safe to show to the user. */
export function getErrorMessage(error, fallback) {
  const detail = error?.response?.data?.detail;

  if (typeof detail === "string") return detail;
  if (error?.code === "ECONNABORTED") return "The server took too long to respond.";

  return fallback;
}

export default api;
