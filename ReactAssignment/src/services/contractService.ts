import type { Contract } from "../types/contract";
import api from "./axios";

export const getContracts = async (): Promise<Contract[]> => {
  await new Promise((resolve) => setTimeout(resolve, 3000));
  const response = await api.get<Contract[]>("/contracts");
  return response.data;
};

