
import { Leaf, LogOut, Menu } from "lucide-react";
import { useAuth } from "../context/AuthContext";

export default function Navbar({ onMenuClick }) {
  const { user, logout } = useAuth();

  return (
    <header className="navbar">
      <button className="mobile-menu" onClick={onMenuClick} aria-label="Open menu">
        <Menu size={22} />
      </button>
      <div className="brand">
        <Leaf size={24} />
        <span>CropWise</span>
      </div>
      <div className="navbar-right">
        <span className="user-name">{user?.name}</span>
        <button className="icon-button" onClick={logout} title="Logout">
          <LogOut size={20} />
        </button>
      </div>
    </header>
  );
}