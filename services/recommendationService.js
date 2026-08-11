import api from "./api";

export const recommendCrop = async (payload) => {
  const { data } = await api.post("/recommendation/predict", payload);
  return data;
};

export const getPredictionHistory = async () => {
  const { data } = await api.get("/recommendation/history");
  return data;
};