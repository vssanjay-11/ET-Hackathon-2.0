import { Bell, Search, Wifi, WifiOff, Clock, User, ShieldAlert, Sparkles, ChevronDown } from 'lucide-react';
import { useData } from '../../context/DataContext';
import { useAuth } from '../../context/AuthContext';
import { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';

export default function TopNav() {
  const { connected, alerts, kpis } = useData();
  const { user, logout } = useAuth();
  const [time, setTime] = useState(new Date());
  const [showNotifs, setShowNotifs] = useState(false);
  const [showProfileMenu, setShowProfileMenu] = useState(false);

  useEffect(() => {
    const timer = setInterval(() => setTime(new Date()), 1000);
    return () => clearInterval(timer);
  }, []);

  const recentAlerts = (alerts || []).slice(0, 6);
  const criticalCount = recentAlerts.filter(a => a.severity === 'critical').length;

  const riskLevel = kpis?.risk_level || 'low';

  return (
    <header className="h-20 flex items-center justify-between px-8 border-b border-[rgba(41,121,255,0.14)] bg-[#0A0F24]/90 backdrop-blur-xl sticky top-0 z-40 select-none shadow-md">
      {/* Search Input */}
      <div className="flex items-center gap-4">
        <div className="relative flex items-center">
          <Search size={16} className="absolute left-3.5 text-[#2979FF]" />
          <input
            type="text"
            placeholder="Search sensors, workers, zones..."
            className="pl-10 pr-4 py-2.5 rounded-xl bg-[#121B36] border border-[rgba(41,121,255,0.2)] text-xs text-white placeholder-[#64748B] outline-none focus:border-[#00E5FF] transition-all w-64 md:w-80 font-medium"
          />
        </div>
      </div>

      {/* Center Live Telemetry Bar */}
      <div className="hidden lg:flex items-center gap-6">
        {/* Clock */}
        <div className="flex items-center gap-2 px-3.5 py-1.5 rounded-xl bg-[#121B36] border border-[rgba(41,121,255,0.15)] text-xs font-mono font-bold text-white">
          <Clock size={14} className="text-[#00E5FF]" />
          <span>{time.toLocaleTimeString('en-IN', { hour12: false })}</span>
        </div>

        {/* Risk Pill */}
        <div className={`flex items-center gap-2 px-3.5 py-1.5 rounded-full text-xs font-extrabold border uppercase tracking-wider ${
          riskLevel === 'critical' ? 'bg-[rgba(255,23,68,0.2)] text-[#FF1744] border-[rgba(255,23,68,0.4)]' :
          riskLevel === 'high' ? 'bg-[rgba(255,171,0,0.2)] text-[#FFAB00] border-[rgba(255,171,0,0.4)]' :
          'bg-[rgba(0,230,118,0.2)] text-[#00E676] border-[rgba(0,230,118,0.4)]'
        }`}>
          <ShieldAlert size={14} />
          <span>Plant Risk: {riskLevel} ({Math.round(kpis?.overall_risk_score || 0)}%)</span>
        </div>

        {/* Live IO Status */}
        <div className="flex items-center gap-2 text-xs font-bold text-[#00E676]">
          {connected ? (
            <>
              <span className="w-2 h-2 rounded-full bg-[#00E676] animate-ping" />
              <Wifi size={14} />
              <span>LIVE TELEMETRY STREAM</span>
            </>
          ) : (
            <span className="text-[#FF1744] flex items-center gap-1.5">
              <WifiOff size={14} /> DISCONNECTED
            </span>
          )}
        </div>
      </div>

      {/* Right User & Notification Controls */}
      <div className="flex items-center gap-4">
        {/* Bell Button */}
        <div className="relative">
          <button
            onClick={() => setShowNotifs(!showNotifs)}
            className="p-2.5 rounded-xl bg-[#121B36] border border-[rgba(41,121,255,0.2)] hover:border-[#00E5FF] transition-all relative cursor-pointer"
          >
            <Bell size={18} className="text-[#2979FF]" />
            {criticalCount > 0 && (
              <span className="absolute -top-1 -right-1 w-5 h-5 bg-[#FF1744] rounded-full text-[10px] text-white flex items-center justify-center font-extrabold shadow-md">
                {criticalCount}
              </span>
            )}
          </button>

          {/* Notifs Dropdown */}
          <AnimatePresence>
            {showNotifs && (
              <motion.div
                initial={{ opacity: 0, y: 10, scale: 0.95 }}
                animate={{ opacity: 1, y: 0, scale: 1 }}
                exit={{ opacity: 0, y: 10, scale: 0.95 }}
                className="absolute right-0 top-14 w-88 bg-[#121B36] border border-[rgba(41,121,255,0.3)] rounded-2xl p-4 z-50 shadow-2xl"
              >
                <div className="flex items-center justify-between pb-3 border-b border-[rgba(255,255,255,0.08)] mb-3">
                  <span className="text-xs font-bold text-white uppercase tracking-wider flex items-center gap-1.5">
                    <Sparkles size={14} className="text-[#00E5FF]" /> Active Safety Alerts ({recentAlerts.length})
                  </span>
                  <button onClick={() => setShowNotifs(false)} className="text-[10px] text-[#94A3B8] hover:text-white">Close</button>
                </div>

                <div className="space-y-2 max-h-80 overflow-y-auto custom-scrollbar pr-1">
                  {recentAlerts.length === 0 ? (
                    <p className="text-xs text-[#94A3B8] py-6 text-center">No alerts active</p>
                  ) : (
                    recentAlerts.map((alert, i) => (
                      <div key={i} className="p-3 rounded-xl bg-[#0A0F24] border border-[rgba(41,121,255,0.15)]">
                        <div className="flex items-center justify-between mb-1">
                          <span className={`badge badge-${alert.severity}`}>{alert.severity}</span>
                          <span className="text-[10px] text-[#94A3B8] font-mono">{alert.zone}</span>
                        </div>
                        <p className="text-xs font-bold text-white">{alert.title}</p>
                      </div>
                    ))
                  )}
                </div>
              </motion.div>
            )}
          </AnimatePresence>
        </div>

        {/* User Profile Pill (Inspired by Maxton & MotaAdmin) */}
        <div className="relative">
          <button
            onClick={() => setShowProfileMenu(!showProfileMenu)}
            className="flex items-center gap-3 pl-3 pr-2 py-1.5 rounded-xl bg-[#121B36] border border-[rgba(41,121,255,0.2)] hover:border-[#00E5FF] transition-all cursor-pointer"
          >
            <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-[#00E5FF] to-[#2979FF] p-[1px]">
              <div className="w-full h-full bg-[#0A0F24] rounded-[7px] flex items-center justify-center">
                <User size={16} className="text-[#00E5FF]" />
              </div>
            </div>
            <div className="hidden sm:block text-left">
              <p className="text-xs font-bold text-white tracking-wide">{user?.name || 'Dr. Ananya Das'}</p>
              <p className="text-[10px] text-[#2979FF] font-semibold">{user?.role || 'HSE Manager'}</p>
            </div>
            <ChevronDown size={14} className="text-[#94A3B8]" />
          </button>

          <AnimatePresence>
            {showProfileMenu && (
              <motion.div
                initial={{ opacity: 0, y: 10, scale: 0.95 }}
                animate={{ opacity: 1, y: 0, scale: 1 }}
                exit={{ opacity: 0, y: 10, scale: 0.95 }}
                className="absolute right-0 top-14 w-48 bg-[#121B36] border border-[rgba(41,121,255,0.3)] rounded-xl p-2 z-50 shadow-2xl"
              >
                <div className="px-3 py-2 border-b border-[rgba(255,255,255,0.08)] mb-1">
                  <p className="text-xs font-bold text-white">{user?.name || 'Dr. Ananya Das'}</p>
                  <p className="text-[10px] text-[#94A3B8]">{user?.email || 'admin@safeshield.ai'}</p>
                </div>
                <button
                  onClick={() => { setShowProfileMenu(false); logout(); }}
                  className="w-full text-left px-3 py-2 rounded-lg text-xs font-bold text-[#FF1744] hover:bg-[rgba(255,23,68,0.1)] transition-colors cursor-pointer"
                >
                  Logout Session
                </button>
              </motion.div>
            )}
          </AnimatePresence>
        </div>
      </div>
    </header>
  );
}
