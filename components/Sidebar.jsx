import { Bot, History, Leaf, LogOut, Sprout, X } from "lucide-react";
import { NavLink } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

export default function Sidebar({ open, onClose }) {
  const { logout } = useAuth();

  const links = [
    { to: "/recommendation", label: "Recommendation", icon: Sprout },
    { to: "/chatbot", label: "Agriculture Chatbot", icon: Bot },
    { to: "/recommendation#history", label: "History", icon: History }
  ];

  return (
    <aside className={`sidebar ${open ? "sidebar-open" : ""}`}>
      <div className="sidebar-top">
        <div className="sidebar-brand"><Leaf size={23} /> CropWise</div>
        <button className="sidebar-close" onClick={onClose}><X size={20} /></button>
      </div>
      <nav>
        {links.map(({ to, label, icon: Icon }) => (
          <NavLink key={label} to={to} className={({ isActive }) => `nav-link ${isActive ? "active" : ""}`} onClick={onClose}>
            <Icon size={19} />
            <span>{label}</span>
          </NavLink>
        ))}
      </nav>
      <button className="sidebar-logout" onClick={logout}>
        <LogOut size={19} /> Logout
      </button>
    </aside>
  );
}