import { createContext, useContext, useEffect, useState } from "react";
import { getCurrentUser, login as loginRequest, logout as logoutRequest, signup as signupRequest } from "../services/authService";

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [user, setUser] = useState(() => {
    try {
      return JSON.parse(localStorage.getItem("cropwise_user")) || null;
    } catch {
      return null;
    }
  });
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const token = localStorage.getItem("cropwise_token");
    if (!token) {
      setLoading(false);
      return;
    }
    getCurrentUser()
      .then((res) => {
        if (res.success) {
          setUser(res.user);
          localStorage.setItem("cropwise_user", JSON.stringify(res.user));
        }
      })
      .catch(() => {
        localStorage.removeItem("cropwise_token");
        localStorage.removeItem("cropwise_user");
        setUser(null);
      })
      .finally(() => setLoading(false));
  }, []);

  const login = async (email, password) => {
    const res = await loginRequest({ email, password });
    localStorage.setItem("cropwise_token", res.token);
    localStorage.setItem("cropwise_user", JSON.stringify(res.user));
    setUser(res.user);
    return res;
  };

  const signup = async (name, email, password) => {
    return signupRequest({ name, email, password });
  };

  const logout = async () => {
    await logoutRequest();
    setUser(null);
  };

  return (
    <AuthContext.Provider value={{ user, loading, login, signup, logout, isAuthenticated: Boolean(user) }}>
      {children}
    </AuthContext.Provider>
  );
}

export const useAuth = () => useContext(AuthContext);