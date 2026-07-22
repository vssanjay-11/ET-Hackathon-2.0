import { useEffect, useState } from 'react';
import { motion } from 'framer-motion';
import { Wrench, AlertTriangle, CheckCircle, Clock, TrendingDown, Cpu } from 'lucide-react';
import { fetchMaintenance } from '../services/api';

const HEALTH_COLOR = (score) => score >= 75 ? '#00E676' : score >= 40 ? '#FFB300' : '#FF3366';

export default function MaintenanceCenter() {
  const [data, setData] = useState(null);

  useEffect(() => {
    const load = () => fetchMaintenance().then(setData).catch(console.error);
    load();
    const interval = setInterval(load, 3000);
    return () => clearInterval(interval);
  }, []);

  if (!data) return <div className="skeleton h-96 w-full rounded-2xl" />;

  return (
    <div className="space-y-8 select-none pb-8">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 glass-card p-6 border-l-4 border-l-[#FFB300]">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <span className="px-2.5 py-0.5 rounded-full bg-[rgba(255,179,0,0.15)] text-[#FFB300] text-[10px] font-bold tracking-widest uppercase border border-[rgba(255,179,0,0.3)]">
              PREDICTIVE MAINTENANCE & RUL
            </span>
          </div>
          <h1 className="text-2xl md:text-3xl font-extrabold text-white tracking-tight flex items-center gap-3">
            <Wrench className="text-[#FFB300]" /> Maintenance Center
          </h1>
        </div>
      </div>

      {/* Summary KPI Strip */}
      <div className="grid grid-cols-2 md:grid-cols-5 gap-4">
        <div className="glass-card p-4 border-l-4 border-l-[#00F2FE]">
          <span className="text-2xl font-extrabold text-white font-mono">{data.total_equipment}</span>
          <p className="text-[10px] text-[#94A3B8] font-bold uppercase tracking-wider mt-1">Total Equipment</p>
        </div>
        <div className="glass-card p-4 border-l-4 border-l-[#00E676]">
          <span className="text-2xl font-extrabold text-[#00E676] font-mono">{data.healthy}</span>
          <p className="text-[10px] text-[#94A3B8] font-bold uppercase tracking-wider mt-1">Healthy</p>
        </div>
        <div className="glass-card p-4 border-l-4 border-l-[#FFB300]">
          <span className="text-2xl font-extrabold text-[#FFB300] font-mono">{data.warning}</span>
          <p className="text-[10px] text-[#94A3B8] font-bold uppercase tracking-wider mt-1">Warning</p>
        </div>
        <div className="glass-card p-4 border-l-4 border-l-[#FF3366]">
          <span className="text-2xl font-extrabold text-[#FF3366] font-mono">{data.critical}</span>
          <p className="text-[10px] text-[#94A3B8] font-bold uppercase tracking-wider mt-1">Critical</p>
        </div>
        <div className="glass-card p-4 border-l-4 border-l-[#9D4EDD]">
          <span className="text-2xl font-extrabold text-[#9D4EDD] font-mono">{data.average_health?.toFixed(1)}%</span>
          <p className="text-[10px] text-[#94A3B8] font-bold uppercase tracking-wider mt-1">Avg Health Score</p>
        </div>
      </div>

      {/* Equipment Cards Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
        {(data.equipment_assessments || []).map((eq, i) => {
          const color = HEALTH_COLOR(eq.health_score);
          return (
            <motion.div
              key={eq.equipment_id}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: i * 0.05 }}
              whileHover={{ y: -4 }}
              className="glass-card p-6 relative overflow-hidden flex flex-col justify-between"
            >
              <div className="absolute top-0 left-0 right-0 h-1" style={{ background: color }} />

              <div>
                <div className="flex items-start justify-between mb-3">
                  <div>
                    <h3 className="text-base font-extrabold text-white">{eq.name}</h3>
                    <p className="text-xs font-mono text-[#94A3B8]">{eq.equipment_type} • {eq.equipment_id}</p>
                  </div>
                  <span className={`badge badge-${eq.status === 'operational' ? 'low' : eq.status === 'warning' ? 'medium' : 'critical'}`}>
                    {eq.status}
                  </span>
                </div>

                {/* Health Score Bar */}
                <div className="mb-4">
                  <div className="flex justify-between text-xs font-bold text-[#94A3B8] mb-1">
                    <span>Equipment Health</span>
                    <span className="font-mono" style={{ color }}>{eq.health_score?.toFixed(1)}%</span>
                  </div>
                  <div className="h-2 rounded-full bg-[rgba(255,255,255,0.05)] overflow-hidden">
                    <motion.div
                      className="h-full rounded-full"
                      style={{ background: color }}
                      initial={{ width: 0 }}
                      animate={{ width: `${eq.health_score}%` }}
                      transition={{ duration: 1 }}
                    />
                  </div>
                </div>

                {/* Telemetry Sensor Grid */}
                <div className="grid grid-cols-3 gap-2 mb-4">
                  <div className="p-2.5 rounded-xl bg-[rgba(255,255,255,0.02)] border border-[rgba(255,255,255,0.05)] text-center">
                    <p className="text-xs font-extrabold text-white font-mono">{eq.temperature?.toFixed(0)}°C</p>
                    <p className="text-[9px] text-[#94A3B8] font-bold uppercase">Temp</p>
                  </div>
                  <div className="p-2.5 rounded-xl bg-[rgba(255,255,255,0.02)] border border-[rgba(255,255,255,0.05)] text-center">
                    <p className="text-xs font-extrabold text-white font-mono">{eq.vibration_level?.toFixed(1)}</p>
                    <p className="text-[9px] text-[#94A3B8] font-bold uppercase">Vibr mm/s</p>
                  </div>
                  <div className="p-2.5 rounded-xl bg-[rgba(255,255,255,0.02)] border border-[rgba(255,255,255,0.05)] text-center">
                    <p className="text-xs font-extrabold text-white font-mono">{eq.motor_current?.toFixed(0)}A</p>
                    <p className="text-[9px] text-[#94A3B8] font-bold uppercase">Current</p>
                  </div>
                </div>

                {/* Remaining Useful Life & Failure Probability */}
                <div className="flex items-center justify-between p-3 rounded-xl bg-[rgba(255,255,255,0.02)] border border-[rgba(0,242,254,0.1)]">
                  <div className="flex items-center gap-1.5">
                    <Clock size={14} className="text-[#00F2FE]" />
                    <span className="text-xs font-semibold text-[#94A3B8]">
                      RUL: <span className="font-bold text-white font-mono">{eq.remaining_useful_life} days</span>
                    </span>
                  </div>
                  <div className="flex items-center gap-1.5">
                    <TrendingDown size={14} className="text-[#FF3366]" />
                    <span className="text-xs font-semibold text-[#94A3B8]">
                      Failure Prob: <span className="font-bold font-mono" style={{ color: eq.failure_probability > 0.5 ? '#FF3366' : '#00E676' }}>
                        {(eq.failure_probability * 100).toFixed(1)}%
                      </span>
                    </span>
                  </div>
                </div>
              </div>

              {/* Recommendation */}
              <p className="text-xs text-[#94A3B8] mt-3 font-medium">{eq.recommendation}</p>
            </motion.div>
          );
        })}
      </div>
    </div>
  );
}
