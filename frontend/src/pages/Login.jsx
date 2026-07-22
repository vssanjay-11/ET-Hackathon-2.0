import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { motion, AnimatePresence } from 'framer-motion';
import { Shield, Eye, EyeOff, Lock, Mail, AlertOctagon, X, Sparkles, Key, Activity, CheckCircle2, ArrowRight } from 'lucide-react';
import { useAuth } from '../context/AuthContext';

export default function Login() {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [showPass, setShowPass] = useState(false);
  const [remember, setRemember] = useState(false);
  const [loading, setLoading] = useState(false);
  const [errorModal, setErrorModal] = useState('');
  const navigate = useNavigate();
  const { login } = useAuth();

  const handleLogin = async (e) => {
    e.preventDefault();
    setLoading(true);
    setErrorModal('');
    try {
      await login(email, password, remember);
      navigate('/dashboard');
    } catch (err) {
      setErrorModal('Access Denied: Invalid Credentials or Account Not Approved by Administrator.');
    } finally {
      setLoading(false);
    }
  };

  const fillDemoAccount = (demoEmail, demoPass) => {
    setEmail(demoEmail);
    setPassword(demoPass);
  };

  return (
    <div
      className="min-h-screen w-full flex items-center justify-center p-4 lg:p-8 relative select-none"
      style={{ background: 'radial-gradient(circle at top right, #131E3D 0%, #0A0F24 60%, #050814 100%)' }}
    >
      {/* Background Ambient Circles */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none">
        <div className="absolute -top-32 -right-32 w-[30rem] h-[30rem] rounded-full bg-[radial-gradient(circle,rgba(41,121,255,0.12)_0%,transparent_70%)] blur-3xl animate-pulse" />
        <div className="absolute -bottom-32 -left-32 w-[30rem] h-[30rem] rounded-full bg-[radial-gradient(circle,rgba(0,229,255,0.08)_0%,transparent_70%)] blur-3xl" />
      </div>

      {/* Main Container Card (Split Hero Layout) */}
      <motion.div
        initial={{ opacity: 0, y: 30, scale: 0.96 }}
        animate={{ opacity: 1, y: 0, scale: 1 }}
        transition={{ duration: 0.5, ease: [0.16, 1, 0.3, 1] }}
        className="w-full max-w-5xl rounded-3xl overflow-hidden shadow-2xl border border-[rgba(41,121,255,0.2)] bg-[#0C132B]/90 backdrop-blur-2xl grid grid-cols-1 lg:grid-cols-12 z-10"
      >
        {/* Left Side: Industrial Hero Illustration & Branding */}
        <div className="lg:col-span-6 p-8 lg:p-12 bg-gradient-to-br from-[#0F1836] via-[#121B3A] to-[#0A0F24] flex flex-col justify-between relative border-b lg:border-b-0 lg:border-r border-[rgba(41,121,255,0.15)]">
          {/* Top Brand Logo */}
          <div className="flex items-center gap-3">
            <div className="w-11 h-11 rounded-xl bg-gradient-to-br from-[#00E5FF] to-[#2979FF] p-[1.5px] shadow-lg shadow-[rgba(0,229,255,0.25)] shrink-0">
              <div className="w-full h-full bg-[#0A0F24] rounded-[10.5px] flex items-center justify-center">
                <Shield size={22} className="text-[#00E5FF]" />
              </div>
            </div>
            <div>
              <span className="text-lg font-extrabold text-white tracking-widest block">SAFE-SHIELD</span>
              <span className="text-[10px] text-[#00E5FF] font-bold tracking-widest uppercase block -mt-0.5">AI X Platform</span>
            </div>
          </div>

          {/* Hero Content */}
          <div className="my-8 space-y-6">
            <span className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-[rgba(0,229,255,0.1)] border border-[rgba(0,229,255,0.25)] text-[#00E5FF] text-xs font-bold uppercase tracking-wider">
              <Sparkles size={13} /> Zero-Harm Industrial Intelligence
            </span>

            <h2 className="text-3xl lg:text-4xl font-extrabold text-white leading-tight">
              Next-Gen Autonomous Safety Command
            </h2>

            <p className="text-sm text-[#94A3B8] leading-relaxed">
              Continuously ingests industrial IoT telemetry, models spatial Digital Twins, predicts machine failures, and coordinates automated emergency responses.
            </p>

            <div className="space-y-3 pt-2">
              <div className="flex items-center gap-3 text-xs font-semibold text-[#E2E8F0]">
                <CheckCircle2 size={16} className="text-[#00E676] shrink-0" />
                <span>5 Autonomous Multi-Agent AI System</span>
              </div>
              <div className="flex items-center gap-3 text-xs font-semibold text-[#E2E8F0]">
                <CheckCircle2 size={16} className="text-[#00E676] shrink-0" />
                <span>2D Interactive SVG Digital Twin Spatial Layout</span>
              </div>
              <div className="flex items-center gap-3 text-xs font-semibold text-[#E2E8F0]">
                <CheckCircle2 size={16} className="text-[#00E676] shrink-0" />
                <span>Factories Act, PESO & DGMS Statutory Compliance</span>
              </div>
            </div>
          </div>

          {/* Footer badge */}
          <div className="pt-4 border-t border-[rgba(255,255,255,0.06)] text-[11px] text-[#64748B] font-medium flex items-center justify-between">
            <span>ET AI Hackathon 2026</span>
            <span className="text-[#00E5FF] font-mono font-bold">v1.0 Operational</span>
          </div>
        </div>

        {/* Right Side: Clean Login Form */}
        <div className="lg:col-span-6 p-8 lg:p-12 flex flex-col justify-center bg-[#0C132B]">
          <div className="mb-8">
            <h3 className="text-2xl font-extrabold text-white tracking-tight">System Login</h3>
            <p className="text-xs text-[#94A3B8] font-medium mt-1">Enter your admin-approved credentials to access the platform</p>
          </div>

          {/* Form */}
          <form onSubmit={handleLogin} className="space-y-5">
            {/* Email Input */}
            <div className="space-y-2">
              <label className="text-xs font-bold text-[#E2E8F0] uppercase tracking-wider block">
                User Email Address
              </label>
              <div className="relative flex items-center">
                <div className="absolute left-3.5 text-[#2979FF] pointer-events-none flex items-center justify-center">
                  <Mail size={18} />
                </div>
                <input
                  type="email"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  placeholder="name@safeshield.ai"
                  required
                  className="w-full pl-11 pr-4 py-3.5 rounded-xl bg-[#121C38] border border-[rgba(41,121,255,0.25)] text-sm text-white placeholder-[#64748B] outline-none focus:border-[#00E5FF] focus:ring-2 focus:ring-[rgba(0,229,255,0.2)] transition-all font-medium"
                />
              </div>
            </div>

            {/* Password Input */}
            <div className="space-y-2">
              <label className="text-xs font-bold text-[#E2E8F0] uppercase tracking-wider block">
                Security Password
              </label>
              <div className="relative flex items-center">
                <div className="absolute left-3.5 text-[#2979FF] pointer-events-none flex items-center justify-center">
                  <Lock size={18} />
                </div>
                <input
                  type={showPass ? 'text' : 'password'}
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  placeholder="Enter security password"
                  required
                  className="w-full pl-11 pr-11 py-3.5 rounded-xl bg-[#121C38] border border-[rgba(41,121,255,0.25)] text-sm text-white placeholder-[#64748B] outline-none focus:border-[#00E5FF] focus:ring-2 focus:ring-[rgba(0,229,255,0.2)] transition-all font-medium"
                />
                <button
                  type="button"
                  onClick={() => setShowPass(!showPass)}
                  className="absolute right-3.5 text-[#64748B] hover:text-[#00E5FF] transition-colors cursor-pointer"
                >
                  {showPass ? <EyeOff size={18} /> : <Eye size={18} />}
                </button>
              </div>
            </div>

            {/* Remember Checkbox */}
            <div className="flex items-center justify-between pt-1">
              <label className="flex items-center gap-2 cursor-pointer select-none">
                <input
                  type="checkbox"
                  checked={remember}
                  onChange={(e) => setRemember(e.target.checked)}
                  className="w-4 h-4 rounded border-[rgba(41,121,255,0.3)] bg-[#0A0F24] accent-[#2979FF]"
                />
                <span className="text-xs font-semibold text-[#94A3B8]">Remember workstation</span>
              </label>
              <a href="#" className="text-xs text-[#00E5FF] font-semibold hover:underline">Forgot password?</a>
            </div>

            {/* Login Button */}
            <motion.button
              type="submit"
              disabled={loading}
              whileHover={{ scale: 1.02 }}
              whileTap={{ scale: 0.98 }}
              className="w-full py-3.5 rounded-xl font-extrabold text-sm text-white bg-gradient-to-r from-[#2979FF] to-[#00E5FF] hover:shadow-lg hover:shadow-[rgba(41,121,255,0.35)] transition-all cursor-pointer flex items-center justify-center gap-2 disabled:opacity-50"
            >
              {loading ? (
                <span>Authenticating Credentials...</span>
              ) : (
                <>
                  <span>Access Command Center</span>
                  <ArrowRight size={16} />
                </>
              )}
            </motion.button>
          </form>

          {/* Quick Select Admin Credentials Helper */}
          <div className="mt-8 pt-6 border-t border-[rgba(255,255,255,0.08)]">
            <p className="text-[11px] font-bold text-[#94A3B8] uppercase tracking-wider mb-3 flex items-center gap-1.5">
              <Key size={13} className="text-[#00E5FF]" /> Quick Select Approved Account:
            </p>
            <div className="space-y-2">
              <button
                type="button"
                onClick={() => fillDemoAccount('admin@safeshield.ai', 'SafeShield2026')}
                className="w-full text-left px-3.5 py-2 rounded-xl bg-[#121B36] border border-[rgba(41,121,255,0.2)] hover:border-[#00E5FF] transition-all flex items-center justify-between text-xs text-white cursor-pointer group"
              >
                <span className="font-semibold text-[#E2E8F0] group-hover:text-white">👑 HSE Manager</span>
                <span className="font-mono text-[11px] text-[#00E5FF]">admin@safeshield.ai</span>
              </button>

              <button
                type="button"
                onClick={() => fillDemoAccount('safety.officer@safeshield.ai', 'Safety2026')}
                className="w-full text-left px-3.5 py-2 rounded-xl bg-[#121B36] border border-[rgba(41,121,255,0.2)] hover:border-[#00E676] transition-all flex items-center justify-between text-xs text-white cursor-pointer group"
              >
                <span className="font-semibold text-[#E2E8F0] group-hover:text-white">🛡️ Safety Inspector</span>
                <span className="font-mono text-[11px] text-[#00E676]">safety.officer@safeshield.ai</span>
              </button>
            </div>
          </div>
        </div>
      </motion.div>

      {/* Animated Access Denied Error Popup Modal */}
      <AnimatePresence>
        {errorModal && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/80 backdrop-blur-md"
          >
            <motion.div
              initial={{ scale: 0.85, y: 20 }}
              animate={{ scale: 1, y: 0 }}
              exit={{ scale: 0.85, y: 20 }}
              className="w-full max-w-md bg-[#121B36] p-6 rounded-2xl border-2 border-[#FF1744] shadow-2xl relative"
            >
              <button
                onClick={() => setErrorModal('')}
                className="absolute top-4 right-4 text-[#94A3B8] hover:text-white transition-colors cursor-pointer"
              >
                <X size={20} />
              </button>

              <div className="flex items-center gap-3 mb-3 text-[#FF1744]">
                <AlertOctagon size={28} />
                <h3 className="text-lg font-extrabold tracking-wide">ACCESS DENIED</h3>
              </div>

              <p className="text-sm text-[#E2E8F0] leading-relaxed font-medium mb-6">
                {errorModal}
              </p>

              <button
                onClick={() => setErrorModal('')}
                className="w-full py-2.5 rounded-xl bg-[#FF1744] text-white font-extrabold text-xs tracking-wider uppercase shadow-lg hover:bg-[#D50000] transition-colors cursor-pointer"
              >
                Dismiss Alert
              </button>
            </motion.div>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
}
