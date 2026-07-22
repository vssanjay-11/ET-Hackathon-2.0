import { NavLink, useLocation } from 'react-router-dom';
import { motion, AnimatePresence } from 'framer-motion';
import {
  LayoutDashboard, Map, Brain, AlertTriangle, ShieldCheck,
  Wrench, BarChart3, ChevronLeft, ChevronRight, Shield, Sparkles
} from 'lucide-react';

const navGroups = [
  {
    title: 'CORE PLATFORM',
    items: [
      { path: '/dashboard', label: 'Command Center', icon: LayoutDashboard, color: '#00E5FF' },
      { path: '/digital-twin', label: 'Digital Twin Studio', icon: Map, color: '#00E676' },
      { path: '/ai-command', label: 'AI Command Center', icon: Brain, color: '#7C4DFF' },
    ]
  },
  {
    title: 'SAFETY & COMPLIANCE',
    items: [
      { path: '/incidents', label: 'Incident Center', icon: AlertTriangle, color: '#FF1744' },
      { path: '/compliance', label: 'Compliance Center', icon: ShieldCheck, color: '#FFAB00' },
      { path: '/maintenance', label: 'Maintenance Center', icon: Wrench, color: '#FF9100' },
      { path: '/analytics', label: 'Analytics Center', icon: BarChart3, color: '#2979FF' },
    ]
  }
];

export default function Sidebar({ collapsed, setCollapsed }) {
  const location = useLocation();

  return (
    <motion.aside
      initial={false}
      animate={{ width: collapsed ? 80 : 270 }}
      transition={{ duration: 0.3, ease: [0.4, 0, 0.2, 1] }}
      className="fixed left-0 top-0 h-screen z-50 flex flex-col select-none shadow-2xl bg-[#070B1A] border-r border-[rgba(41,121,255,0.15)]"
    >
      {/* Brand Header */}
      <div className="flex items-center gap-3.5 px-4 h-20 border-b border-[rgba(41,121,255,0.12)] bg-[#090F24]">
        <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-[#00E5FF] to-[#2979FF] p-[1.5px] shrink-0 shadow-lg shadow-[rgba(0,229,255,0.25)]">
          <div className="w-full h-full bg-[#0A0F24] rounded-[10.5px] flex items-center justify-center">
            <Shield size={22} className="text-[#00E5FF]" />
          </div>
        </div>

        <AnimatePresence mode="wait">
          {!collapsed && (
            <motion.div
              initial={{ opacity: 0, x: -10 }}
              animate={{ opacity: 1, x: 0 }}
              exit={{ opacity: 0, x: -10 }}
              transition={{ duration: 0.2 }}
              className="overflow-hidden whitespace-nowrap"
            >
              <div className="flex items-center gap-1.5">
                <span className="text-base font-extrabold text-white tracking-wider">
                  SAFE-SHIELD
                </span>
                <Sparkles size={12} className="text-[#00E5FF]" />
              </div>
              <span className="text-[10px] block text-[#00E5FF] font-extrabold tracking-widest uppercase opacity-90 -mt-0.5">
                AI X Platform
              </span>
            </motion.div>
          )}
        </AnimatePresence>
      </div>

      {/* Navigation Group List */}
      <nav className="flex-1 py-6 px-3 space-y-6 overflow-y-auto custom-scrollbar">
        {navGroups.map((group, gi) => (
          <div key={gi} className="space-y-1.5">
            {!collapsed && (
              <h4 className="px-3 text-[10px] font-extrabold text-[#64748B] uppercase tracking-widest mb-2">
                {group.title}
              </h4>
            )}

            {group.items.map(({ path, label, icon: Icon, color }) => {
              const isActive = location.pathname === path;
              return (
                <NavLink key={path} to={path} className="block">
                  <motion.div
                    whileHover={{ scale: 1.02, x: collapsed ? 0 : 3 }}
                    whileTap={{ scale: 0.98 }}
                    className={`relative flex items-center gap-3.5 px-3.5 py-3 rounded-xl cursor-pointer transition-all duration-200 group ${
                      isActive
                        ? 'bg-[#2979FF] text-white shadow-lg shadow-[rgba(41,121,255,0.35)] font-bold'
                        : 'text-[#94A3B8] hover:text-white hover:bg-[rgba(255,255,255,0.04)] font-semibold'
                    }`}
                  >
                    <div
                      className="p-1.5 rounded-lg shrink-0 transition-colors"
                      style={{
                        color: isActive ? '#FFFFFF' : color,
                        background: isActive ? 'rgba(255,255,255,0.15)' : 'transparent',
                      }}
                    >
                      <Icon size={19} />
                    </div>

                    {!collapsed && (
                      <span className="text-sm whitespace-nowrap">
                        {label}
                      </span>
                    )}

                    {/* Tooltip on Collapsed */}
                    {collapsed && (
                      <div className="absolute left-full ml-3 px-3 py-1.5 rounded-lg bg-[#121B36] border border-[rgba(41,121,255,0.3)] text-xs font-bold text-white whitespace-nowrap opacity-0 pointer-events-none group-hover:opacity-100 transition-opacity duration-200 shadow-2xl z-50">
                        {label}
                      </div>
                    )}
                  </motion.div>
                </NavLink>
              );
            })}
          </div>
        ))}
      </nav>

      {/* Collapse Toggle */}
      <div className="p-3 border-t border-[rgba(41,121,255,0.12)] bg-[#090F24]">
        <button
          onClick={() => setCollapsed(!collapsed)}
          className="w-full flex items-center justify-center gap-2 py-2.5 rounded-xl text-[#94A3B8] hover:text-white hover:bg-[rgba(41,121,255,0.1)] transition-all cursor-pointer"
        >
          {collapsed ? <ChevronRight size={20} className="text-[#00E5FF]" /> : (
            <>
              <ChevronLeft size={18} className="text-[#00E5FF]" />
              <span className="text-xs font-bold tracking-wider text-[#94A3B8]">Collapse Menu</span>
            </>
          )}
        </button>
      </div>
    </motion.aside>
  );
}
