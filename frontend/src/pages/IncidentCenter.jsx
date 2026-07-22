import { useEffect, useState } from 'react';
import { motion } from 'framer-motion';
import { AlertTriangle, Download, FileText, CheckCircle2, ShieldAlert } from 'lucide-react';
import { fetchIncidents } from '../services/api';

export default function IncidentCenter() {
  const [data, setData] = useState(null);
  const [filter, setFilter] = useState('all');

  useEffect(() => {
    fetchIncidents().then(setData).catch(console.error);
    const interval = setInterval(() => fetchIncidents().then(setData).catch(console.error), 5000);
    return () => clearInterval(interval);
  }, []);

  const incidents = data?.incidents || [];
  const filtered = filter === 'all' ? incidents : incidents.filter(i => i.severity === filter);

  return (
    <div className="space-y-8 select-none pb-8">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 glass-card p-6 border-l-4 border-l-[#FF3366]">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <span className="px-2.5 py-0.5 rounded-full bg-[rgba(255,51,102,0.15)] text-[#FF3366] text-[10px] font-bold tracking-widest uppercase border border-[rgba(255,51,102,0.3)]">
              INCIDENT INTELLIGENCE & RCA
            </span>
          </div>
          <h1 className="text-2xl md:text-3xl font-extrabold text-white tracking-tight flex items-center gap-3">
            <AlertTriangle className="text-[#FF3366]" /> Incident Center
          </h1>
        </div>

        <div className="flex items-center gap-3 flex-wrap">
          <div className="flex items-center gap-1 bg-[rgba(255,255,255,0.03)] border border-[rgba(0,242,254,0.15)] rounded-xl p-1">
            {['all', 'critical', 'high', 'medium', 'low'].map(f => (
              <button
                key={f}
                onClick={() => setFilter(f)}
                className={`px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer ${
                  filter === f
                    ? 'bg-[#00F2FE] text-[#070B14] shadow-md shadow-[rgba(0,242,254,0.3)]'
                    : 'text-[#94A3B8] hover:text-white'
                }`}
              >
                {f.toUpperCase()}
              </button>
            ))}
          </div>

          <motion.button
            whileHover={{ scale: 1.03 }}
            whileTap={{ scale: 0.97 }}
            className="flex items-center gap-2 px-4 py-2 rounded-xl bg-gradient-to-r from-[#00F2FE] to-[#00E676] text-[#070B14] text-xs font-extrabold shadow-lg shadow-[rgba(0,242,254,0.2)] cursor-pointer"
          >
            <Download size={15} /> Export Report PDF
          </motion.button>
        </div>
      </div>

      {/* Incident Summary Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-5">
        <div className="glass-card p-5 border-l-4 border-l-[#00F2FE]">
          <span className="text-3xl font-extrabold text-white font-mono">{data?.total || 0}</span>
          <p className="text-xs text-[#94A3B8] font-bold uppercase tracking-wider mt-1">Total Incidents On Record</p>
        </div>
        <div className="glass-card p-5 border-l-4 border-l-[#FFB300]">
          <span className="text-3xl font-extrabold text-[#FFB300] font-mono">{data?.open || 0}</span>
          <p className="text-xs text-[#94A3B8] font-bold uppercase tracking-wider mt-1">Under Investigation</p>
        </div>
        <div className="glass-card p-5 border-l-4 border-l-[#00E676]">
          <span className="text-3xl font-extrabold text-[#00E676] font-mono">{data?.resolved || 0}</span>
          <p className="text-xs text-[#94A3B8] font-bold uppercase tracking-wider mt-1">Resolved & Closed</p>
        </div>
      </div>

      {/* Incident Timeline List */}
      <div className="glass-card p-6">
        <h3 className="text-xs font-extrabold text-[#94A3B8] uppercase tracking-wider mb-6 border-b border-[rgba(255,255,255,0.06)] pb-3">
          Chronological Incident Timeline & Diagnostics
        </h3>

        <div className="space-y-6">
          {filtered.map((inc, i) => (
            <motion.div
              key={inc.incident_id || i}
              initial={{ opacity: 0, y: 15 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: i * 0.08 }}
              className="relative pl-6 pb-6 border-l-2 border-[rgba(0,242,254,0.2)] last:pb-0"
            >
              {/* Timeline Dot */}
              <div
                className="absolute -left-[7px] top-0 w-3.5 h-3.5 rounded-full shadow-lg"
                style={{
                  background: inc.severity === 'critical' ? '#FF3366' : inc.severity === 'high' ? '#FF9100' : inc.severity === 'medium' ? '#FFB300' : '#00E676',
                  boxShadow: `0 0 10px ${inc.severity === 'critical' ? '#FF3366' : '#00E676'}`,
                }}
              />

              <div className="glass-light p-5 ml-2 hover:border-[rgba(0,242,254,0.3)] transition-all">
                <div className="flex items-center gap-3 mb-2 flex-wrap">
                  <span className={`badge badge-${inc.severity}`}>{inc.severity}</span>
                  <span className="text-xs font-mono font-bold text-[#00F2FE]">{inc.incident_id}</span>
                  <span className="text-xs font-semibold text-[#94A3B8]">Zone: {inc.zone}</span>
                  <span className="text-xs ml-auto font-mono text-[#64748B]">{inc.timestamp?.substring(0, 10)}</span>
                </div>

                <h4 className="text-base font-extrabold text-white mb-1.5">{inc.title}</h4>
                <p className="text-xs text-[#94A3B8] leading-relaxed mb-4">{inc.description}</p>

                {/* Root Cause Analysis Box */}
                {inc.root_cause && (
                  <div className="mb-3 p-3.5 rounded-xl bg-[rgba(255,145,0,0.08)] border border-[rgba(255,145,0,0.25)]">
                    <p className="text-xs font-extrabold text-[#FF9100] mb-1 flex items-center gap-1.5">
                      <ShieldAlert size={14} /> Root Cause Analysis (RCA)
                    </p>
                    <p className="text-xs text-[#F1F5F9] font-medium">{inc.root_cause}</p>
                  </div>
                )}

                {/* Corrective Action Box */}
                {inc.corrective_action && (
                  <div className="p-3.5 rounded-xl bg-[rgba(0,230,118,0.08)] border border-[rgba(0,230,118,0.25)]">
                    <p className="text-xs font-extrabold text-[#00E676] mb-1 flex items-center gap-1.5">
                      <CheckCircle2 size={14} /> Corrective Action Plan
                    </p>
                    <p className="text-xs text-[#F1F5F9] font-medium">{inc.corrective_action}</p>
                  </div>
                )}
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </div>
  );
}
