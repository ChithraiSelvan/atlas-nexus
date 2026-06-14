import axios from "axios";

const API =
  "http://127.0.0.1:8000";

export const getDashboardSummary =
  () =>
    axios.get(
      `${API}/dashboard/summary`
    );

export const askAtlas =
  (question) =>
    axios.get(
      `${API}/agent/ask?question=${encodeURIComponent(question)}`
    );