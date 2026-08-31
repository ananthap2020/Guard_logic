const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

export async function getStats() {
  const response = await fetch(`${API_URL}/api/stats`);

  if (!response.ok) {
    throw new Error("Failed to fetch stats");
  }

  return response.json();
}

export async function getRecentSchedule() {
  const response = await fetch(`${API_URL}/api/schedule/recent`);

  if (!response.ok) {
    throw new Error("Failed to fetch recent schedule");
  }

  return response.json();
}
export async function replanSchedule(data) {
  const response = await fetch(`${API_URL}/api/replan`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(data),
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || "Replanning failed");
  }

  return response.json();
}

export async function getSchedule() {
  const response = await fetch(`${API_URL}/api/schedule`);

  if (!response.ok) {
    throw new Error("Failed to fetch schedule");
  }

  return response.json();
}

export async function getCompanies() {
  const response = await fetch(`${API_URL}/api/companies`);

  if (!response.ok) {
    throw new Error("Failed to fetch companies");
  }

  return response.json();
}

export async function getStudents() {
  const response = await fetch(`${API_URL}/api/students`);

  if (!response.ok) {
    throw new Error("Failed to fetch students");
  }

  return response.json();
}

export async function getRooms() {
  const response = await fetch(`${API_URL}/api/rooms`);

  if (!response.ok) {
    throw new Error("Failed to fetch rooms");
  }

  return response.json();
}

export async function getReplanResult() {
  const response = await fetch(`${API_URL}/api/replan/result`);

  if (!response.ok) {
    throw new Error("Failed to fetch replan result");
  }

  return response.json();
}