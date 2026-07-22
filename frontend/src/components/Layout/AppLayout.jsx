import { useState } from 'react';
import { Outlet } from 'react-router-dom';
import { motion } from 'framer-motion';
import Sidebar from './Sidebar';
import TopNav from './TopNav';

export default function AppLayout() {
  const [collapsed, setCollapsed] = useState(false);

  return (
    <div className="flex min-h-screen bg-[#070B14] text-[#F1F5F9] font-sans antialiased overflow-x-hidden relative">
      {/* Background Ambient Glow Orbs */}
      <div className="fixed inset-0 pointer-events-none overflow-hidden z-0">
        <div className="absolute -top-40 -left-40 w-96 h-96 rounded-full bg-[radial-gradient(circle,rgba(0,242,254,0.06)_0%,transparent_70%)] blur-3xl animate-pulse" />
        <div className="absolute top-1/3 -right-40 w-96 h-96 rounded-full bg-[radial-gradient(circle,rgba(157,78,221,0.05)_0%,transparent_70%)] blur-3xl" />
        <div className="absolute -bottom-40 left-1/3 w-96 h-96 rounded-full bg-[radial-gradient(circle,rgba(0,230,118,0.05)_0%,transparent_70%)] blur-3xl" />
      </div>

      {/* Sidebar Component */}
      <Sidebar collapsed={collapsed} setCollapsed={setCollapsed} />

      {/* Main Screen Container dynamically shifting with ample breathing room */}
      <motion.div
        initial={false}
        animate={{ marginLeft: collapsed ? 84 : 280 }}
        transition={{ duration: 0.35, ease: [0.4, 0, 0.2, 1] }}
        className="flex-1 flex flex-col min-w-0 min-h-screen relative z-10"
      >
        <TopNav />
        <main className="flex-1 p-6 md:p-8 lg:p-10 max-w-[1920px] w-full mx-auto">
          <Outlet />
        </main>
      </motion.div>
    </div>
  );
}
