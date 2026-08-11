import api from "./api";

export const sendChatMessage = async (message) => {
  const { data } = await api.post("/chatbot/chat", { message });
  return data;
};
