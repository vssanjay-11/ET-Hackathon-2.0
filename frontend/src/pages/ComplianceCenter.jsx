import { useEffect, useState } from 'react';
import { motion } from 'framer-motion';
import { ShieldCheck, AlertCircle, CheckCircle, Clock, FileWarning, Sparkles } from 'lucide-react';
import { fetchCompliance } from '../services/api';

const REG_COLORS = {
  'Factories Act 1948': '#00F2FE',
  'PESO': '#FFB300',
  'DGMS': '#9D4EDD',
  'Fire Safety Act': '#FF3366',
  'Environment Protection Act': '#00E676',
};

export default function ComplianceCenter() {
  const [data, setData] = useState(null);

  useEffect(() => {
    const load = () => fetchCompliance().then(setData).catch(console.error);
    load();
    const interval = setInterval(load, 5000);
    return () => clearInterval(interval);
  }, []);

  if (!data) return <div className="skeleton h-96 w-full rounded-2xl" />;

  return (
    <div className="space-y-8 select-none pb-8">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 glass-card p-6 border-l-4 border-l-[#00E676]">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <span className="px-2.5 py-0.5 rounded-full bg-[rgba(0,230,118,0.15)] text-[#00E676] text-[10px] font-bold tracking-widest uppercase border border-[rgba(0,230,118,0.3)]">
              STATUTORY COMPLIANCE MONITORING
            </span>
          </div>
          <h1 className="text-2xl md:text-3xl font-extrabold text-white tracking-tight flex items-center gap-3">
            <ShieldCheck className="text-[#00E676]" /> Compliance Center
          </h1>
        </div>
      </div>

      {/* Overall Score Banner */}
      <div className="glass-card p-6 glow-emerald">
        <div className="flex flex-col md:flex-row items-center gap-8">
          <div className="relative w-28 h-28 shrink-0">
            <svg width={112} height={112} className="-rotate-90">
              <circle cx={56} cy={56} r={46} fill="none" stroke="rgba(255,255,255,0.06)" strokeWidth="8" />
              <motion.circle
                cx={56}
                cy={56}
                r={46}
                fill="none"
                stroke={data.overall_compliance >= 80 ? '#00E676' : data.overall_compliance >= 60 ? '#FFB300' : '#FF3366'}
                strokeWidth="8"
                strokeLinecap="round"
                strokeDasharray={289}
                initial={{ strokeDashoffset: 289 }}
                animate={{ strokeDashoffset: 289 - (data.overall_compliance / 100) * 289 }}
                transition={{ duration: 1.2 }}
                style={{ filter: 'drop-shadow(0 0 10px #00E676)' }}
              />
            </svg>
            <div className="absolute inset-0 flex flex-col items-center justify-center">
              <span className="text-2xl font-extrabold text-white font-mono">{data.overall_compliance?.toFixed(1)}%</span>
              <span className="text-[9px] text-[#94A3B8] font-bold uppercase">Overall</span>
            </div>
          </div>

          <div className="flex-1 grid grid-cols-2 sm:grid-cols-4 gap-4 w-full">
            <div className="p-3.5 rounded-xl bg-[rgba(255,255,255,0.02)] border border-[rgba(0,242,254,0.15)]">
              <span className="text-2xl font-extrabold text-[#00F2FE] font-mono">{data.total_regulations}</span>
              <p className="text-[10px] text-[#94A3B8] font-bold uppercase tracking-wider mt-1">Regulations</p>
            </div>
            <div className="p-3.5 rounded-xl bg-[rgba(255,255,255,0.02)] border border-[rgba(0,230,118,0.15)]">
              <span className="text-2xl font-extrabold text-[#00E676] font-mono">{data.compliant}</span>
              <p className="text-[10px] text-[#94A3B8] font-bold uppercase tracking-wider mt-1">Compliant</p>
            </div>
            <div className="p-3.5 rounded-xl bg-[rgba(255,255,255,0.02)] border border-[rgba(255,51,102,0.15)]">
              <span className="text-2xl font-extrabold text-[#FF3366] font-mono">{data.non_compliant}</span>
              <p className="text-[10px] text-[#94A3B8] font-bold uppercase tracking-wider mt-1">Non-Compliant</p>
            </div>
            <div className="p-3.5 rounded-xl bg-[rgba(255,255,255,0.02)] border border-[rgba(255,179,0,0.15)]">
              <span className="text-2xl font-extrabold text-[#FFB300] font-mono">{data.pending}</span>
              <p className="text-[10px] text-[#94A3B8] font-bold uppercase tracking-wider mt-1">Pending Audit</p>
            </div>
          </div>
        </div>
      </div>

      {/* Regulation Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
        {Object.entries(data.regulation_summaries || {}).map(([reg, summary], i) => {
          const color = REG_COLORS[reg] || '#00F2FE';
          return (
            <motion.div
              key={reg}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: i * 0.08 }}
              whileHover={{ y: -4 }}
              className="glass-card p-6 relative overflow-hidden flex flex-col justify-between"
            >
              <div className="absolute top-0 left-0 right-0 h-1" style={{ background: color }} />
              <div>
                <h3 className="text-base font-extrabold text-white mb-2">{reg}</h3>
                <div className="flex items-center gap-3 mb-4">
                  <span className={`badge badge-${summary.status === 'compliant' ? 'low' : summary.status === 'pending' ? 'medium' : 'critical'}`}>
                    {summary.status}
                  </span>
                  <span className="text-xs text-[#94A3B8] font-medium">{summary.violations} active violation(s)</span>
                </div>

                <div className="space-y-1.5 mb-2">
                  <div className="flex justify-between text-xs font-bold text-[#94A3B8]">
                    <span>Compliance Score</span>
                    <span className="font-mono" style={{ color }}>{summary.compliance_percentage?.toFixed(1)}%</span>
                  </div>
                  <div className="h-2 rounded-full bg-[rgba(255,255,255,0.05)] overflow-hidden">
                    <motion.div
                      className="h-full rounded-full"
                      style={{ background: color }}
                      initial={{ width: 0 }}
                      animate={{ width: `${summary.compliance_percentage}%` }}
                      transition={{ duration: 1 }}
                    />
                  </div>
                </div>
              </div>
            </motion.div>
          );
        })}
      </div>
    </div>
  );
}
