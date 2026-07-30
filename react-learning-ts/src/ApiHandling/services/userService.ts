import api from "./axios";
import { User } from "../types/user";

export const getUsers = () => {
  return api.get("/users");
};

export const addUser = (user: Omit<User, "id">) => {
  return api.post("/users", user);
};

export const updateUser = (id: number,user: Omit<User, "id">) => {
  return api.put(`/users/${id}`, user);
};

export const patchUser = (id: number,role: string) => {
  return api.patch(`/users/${id}`, {role,});
};

export const deleteUser = (id: number) => {
  return api.delete(`/users/${id}`);
};

export const getUsersByRole = (role: string) => {
  return api.get("/users", {
    params: {
      role: role,
    },
  });
};