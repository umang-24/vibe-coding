const API_URL = "http://localhost:8000/api/v1";

export async function createAgent(userInput: string) {
  const response = await fetch(`${API_URL}/agents/create`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ user_input: userInput }),
  });
  
  if (!response.ok) {
    throw new Error("Failed to create agent");
  }
  
  return response.json();
}
