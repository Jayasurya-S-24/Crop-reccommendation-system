import { useState } from "react";
import { Navigate, Route, Routes } from "react-router-dom";
import Navbar from "./components/Navbar";
import Sidebar from "./components/Sidebar";
import ProtectedRoute from "./components/ProtectedRoute";
import Loading from "./components/Loading";
import Login from "./pages/Login";
import Signup from "./pages/Signup";
import Recommendation from "./pages/Recommendation";
import Chatbot from "./pages/Chatbot";
import { useAuth } from "./context/AuthContext";

function AppLayout() {
  const [sidebarOpen, setSidebarOpen] = useState(false);
  return <div className="app-shell">
    <Sidebar open={sidebarOpen} onClose={() => setSidebarOpen(false)} />
    <div className="main-shell">
      <Navbar onMenuClick={() => setSidebarOpen(true)} />
      <main><Routes>
        <Route path="/recommendation" element={<Recommendation />} />
        <Route path="/chatbot" element={<Chatbot />} />
        <Route path="*" element={<Navigate to="/recommendation" replace />} />
      </Routes></main>
    </div>
  </div>;
}

export default function App() {
  const { loading, isAuthenticated } = useAuth();
  if (loading) return <Loading text="Starting CropWise..." />;
  return <Routes>
    <Route path="/login" element={isAuthenticated ? <Navigate to="/recommendation" replace /> : <Login />} />
    <Route path="/signup" element={isAuthenticated ? <Navigate to="/recommendation" replace /> : <Signup />} />
    <Route element={<ProtectedRoute />}><Route path="/*" element={<AppLayout />} /></Route>
    <Route path="*" element={<Navigate to={isAuthenticated ? "/recommendation" : "/login"} replace />} />
  </Routes>;
}
