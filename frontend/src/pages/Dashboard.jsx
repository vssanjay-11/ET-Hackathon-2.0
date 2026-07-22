import { useEffect, useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import {
  Activity, Users, Radio, AlertTriangle, Wrench, Cloud,
  ShieldCheck, Zap, ThermometerSun, Wind, Sparkles, ArrowRight, CheckCircle2, Shield
} from 'lucide-react';
import { AreaChart, Area, XAxis, YAxis, Tooltip, ResponsiveContainer } from 'recharts';
import { fetchDashboard } from '../services/api';
import { useData } from '../context/DataContext';
import KPICard from '../components/common/KPICard';
import RiskGauge from '../components/common/RiskGauge';

export default function Dashboard() {
  const [dashboard, setDashboard] = useState(null);
  const { kpis, alerts, riskAssessment } = useData();

  useEffect(() => {
    const load = () => fetchDashboard().then(setDashboard).catch(console.error);
    load();
    const interval = setInterval(load, 3000);
    return () => clearInterval(interval);
  }, []);

  const d = dashboard;
  const liveKpis = kpis || d?.kpis;

  const staggerChildren = { hidden: {}, show: { transition: { staggerChildren: 0.08 } } };
  const fadeUp = { hidden: { opacity: 0, y: 20 }, show: { opacity: 1, y: 0 } };

  return (
    <div className="space-y-8 select-none pb-8">
      {/* Welcome Banner Card (Inspired by Maxton Reference Image 4) */}
      <div className="card-panel p-8 bg-gradient-to-r from-[#121B36] via-[#16244C] to-[#121B36] relative overflow-hidden flex flex-col md:flex-row md:items-center justify-between gap-6 border-l-4 border-l-[#2979FF]">
        <div>
          <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-[rgba(0,229,255,0.12)] border border-[rgba(0,229,255,0.25)] text-[#00E5FF] text-xs font-bold uppercase tracking-wider mb-3">
            <Sparkles size={13} /> {liveKpis?.current_shift || 'Morning Shift Active'}
          </span>
          <h1 className="text-2xl lg:text-3xl font-extrabold text-white tracking-tight">
            Welcome back, Dr. Ananya Das!
          </h1>
          <p className="text-sm text-[#94A3B8] font-medium mt-1">
            Plant Operations status is currently <span className="text-[#00E676] font-bold">{liveKpis?.plant_status || 'Operational'}</span>. All 5 AI agents are running telemetry diagnostics.
          </p>
        </div>

        <div className="flex items-center gap-4 shrink-0">
          <div className="px-5 py-3 rounded-2xl bg-[#0A0F24]/80 border border-[rgba(41,121,255,0.25)] text-center">
            <span className="text-[10px] font-extrabold text-[#94A3B8] uppercase block">Emergency Status</span>
            <span className="text-sm font-extrabold text-[#00E676] tracking-wider font-mono">
              {liveKpis?.emergency_status?.toUpperCase() || 'ALL CLEAR'}
            </span>
          </div>
        </div>
      </div>

      {/* Solid High-Contrast KPI Cards (Inspired by MotaAdmin Reference Image 3) */}
      <motion.div variants={staggerChildren} initial="hidden" animate="show"
        className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-5">
        <motion.div variants={fadeUp}>
          <KPICard title="Active Workers" value={liveKpis?.active_workers || 0} icon={<Users size={22}/>} variant="cyan" subtitle={`${liveKpis?.workers_in_hazard_zone || 0} in hazard zone`}/>
        </motion.div>
        <motion.div variants={fadeUp}>
          <KPICard title="Online Sensors" value={liveKpis?.online_sensors || 0} suffix={`/${liveKpis?.total_sensors || 0}`} icon={<Radio size={22}/>} variant="emerald"/>
        </motion.div>
        <motion.div variants={fadeUp}>
          <KPICard title="Critical Alerts" value={liveKpis?.critical_alerts || 0} icon={<AlertTriangle size={22}/>} color="#FF1744"/>
        </motion.div>
        <motion.div variants={fadeUp}>
          <KPICard title="Equipment Health" value={liveKpis?.equipment_health || 85} suffix="%" icon={<Wrench size={22}/>} color="#FFAB00"/>
        </motion.div>
        <motion.div variants={fadeUp}>
          <KPICard title="Compliance Score" value={liveKpis?.compliance_score || 87} suffix="%" icon={<ShieldCheck size={22}/>} variant="purple"/>
        </motion.div>
      </motion.div>

      {/* Main Content Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">

        {/* Risk Gauge + AI Reasoning Diagnostic (8 Columns) */}
        <div className="lg:col-span-8 card-panel p-6 flex flex-col justify-between">
          <div className="flex items-center justify-between border-b border-[rgba(255,255,255,0.06)] pb-4 mb-4">
            <h3 className="text-sm font-extrabold text-white uppercase tracking-wider flex items-center gap-2">
              <Shield size={18} className="text-[#00E5FF]" /> Risk Fusion Engine & Category Diagnostics
            </h3>
            <span className="text-xs font-bold text-[#00E5FF] bg-[rgba(0,229,255,0.12)] px-3 py-1 rounded-lg border border-[rgba(0,229,255,0.25)]">
              Multi-Agent AI
            </span>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-12 gap-6 items-center">
            {/* Risk Gauge (5 Cols) */}
            <div className="md:col-span-5 flex justify-center border-b md:border-b-0 md:border-r border-[rgba(255,255,255,0.06)] pb-4 md:pb-0 md:pr-4">
              <RiskGauge
                score={liveKpis?.overall_risk_score || d?.kpis?.overall_risk_score || 0}
                level={liveKpis?.risk_level || d?.kpis?.risk_level || 'low'}
              />
            </div>

            {/* Category Breakdown (7 Cols) */}
            <div className="md:col-span-7 space-y-3">
              <div className="p-3.5 rounded-xl bg-[#0A0F24] border border-[rgba(41,121,255,0.15)] mb-3">
                <p className="text-xs text-[#E2E8F0] font-medium leading-relaxed">
                  {riskAssessment?.reasoning || d?.risk_assessment?.reasoning || 'Analyzing plant telemetry...'}
                </p>
              </div>

              {Object.entries(riskAssessment?.risk_categories || d?.risk_assessment?.risk_categories || {}).map(([cat, val]) => (
                <div key={cat} className="space-y-1">
                  <div className="flex justify-between text-xs font-bold text-[#94A3B8]">
                    <span>{cat}</span>
                    <span className="font-mono text-white">{Math.round(val)}%</span>
                  </div>
                  <div className="h-2 rounded-full bg-[#0A0F24] overflow-hidden">
                    <motion.div
                      initial={{ width: 0 }} animate={{ width: `${Math.min(val, 100)}%` }}
                      transition={{ duration: 1 }}
                      className="h-full rounded-full"
                      style={{ background: val > 70 ? '#FF1744' : val > 40 ? '#FFAB00' : '#00E676' }}
                    />
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* Live Alerts Stream (4 Columns) */}
        <div className="lg:col-span-4 card-panel p-6 flex flex-col justify-between">
          <div className="flex items-center justify-between border-b border-[rgba(255,255,255,0.06)] pb-4 mb-4">
            <h3 className="text-sm font-extrabold text-white uppercase tracking-wider flex items-center gap-2">
              <AlertTriangle size={18} className="text-[#FF1744]" /> Live Safety Stream
            </h3>
            <span className="text-xs font-bold text-[#FF1744] bg-[rgba(255,23,68,0.15)] px-2.5 py-0.5 rounded-full">
              {(alerts?.length ? alerts : d?.recent_alerts || []).length} Alerts
            </span>
          </div>

          <div className="space-y-3 max-h-[380px] overflow-y-auto custom-scrollbar pr-1 flex-1">
            <AnimatePresence>
              {(alerts?.length ? alerts : d?.recent_alerts || []).slice(0, 6).map((alert, i) => (
                <motion.div
                  key={`${alert.id || i}-${i}`}
                  initial={{ opacity: 0, x: -10 }}
                  animate={{ opacity: 1, x: 0 }}
                  className="p-3.5 rounded-xl bg-[#0A0F24] border border-[rgba(41,121,255,0.15)] hover:border-[#00E5FF] transition-all"
                >
                  <div className="flex items-center justify-between mb-1.5">
                    <span className={`badge badge-${alert.severity}`}>{alert.severity}</span>
                    <span className="text-[10px] font-mono text-[#94A3B8]">{alert.zone}</span>
                  </div>
                  <p className="text-xs font-bold text-white mb-1">{alert.title}</p>
                  {alert.ai_recommendation && (
                    <p className="text-[11px] text-[#00E5FF] font-medium mt-1">
                      💡 {alert.ai_recommendation}
                    </p>
                  )}
                </motion.div>
              ))}
            </AnimatePresence>
          </div>
        </div>
      </div>

      {/* Real-time Recharts Strip */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <LiveMiniChart title="Overall Risk Score Telemetry" dataKey="overall_risk_score" color="#FF1744" kpis={liveKpis} />
        <LiveMiniChart title="Equipment Health Index Telemetry" dataKey="equipment_health" color="#00E676" kpis={liveKpis} />
      </div>
    </div>
  );
}

function LiveMiniChart({ title, dataKey, color, kpis }) {
  const [data, setData] = useState([]);

  useEffect(() => {
    if (kpis?.[dataKey] !== undefined) {
      setData(prev => {
        const next = [...prev, { time: new Date().toLocaleTimeString('en-IN', { hour12: false, second: '2-digit', minute: '2-digit' }), value: kpis[dataKey] }];
        return next.slice(-25);
      });
    }
  }, [kpis, dataKey]);

  return (
    <div className="card-panel p-6">
      <h3 className="text-xs font-extrabold text-[#94A3B8] uppercase tracking-wider mb-4 border-b border-[rgba(255,255,255,0.06)] pb-3">
        {title}
      </h3>
      <ResponsiveContainer width="100%" height={170}>
        <AreaChart data={data}>
          <defs>
            <linearGradient id={`grad-${dataKey}`} x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor={color} stopOpacity={0.45} />
              <stop offset="100%" stopColor={color} stopOpacity={0} />
            </linearGradient>
          </defs>
          <XAxis dataKey="time" tick={{ fontSize: 10, fill: '#94A3B8' }} axisLine={false} tickLine={false} />
          <YAxis tick={{ fontSize: 10, fill: '#94A3B8' }} axisLine={false} tickLine={false} width={32} />
          <Tooltip contentStyle={{ background: '#0A0F24', border: '1px solid rgba(41,121,255,0.3)', borderRadius: 12, fontSize: 11 }} />
          <Area type="monotone" dataKey="value" stroke={color} fill={`url(#grad-${dataKey})`} strokeWidth={2.5} dot={false} />
        </AreaChart>
      </ResponsiveContainer>
    </div>
  );
}
