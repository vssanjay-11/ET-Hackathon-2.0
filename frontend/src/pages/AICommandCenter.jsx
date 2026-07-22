import { useEffect, useState } from 'react';
import { motion } from 'framer-motion';
import { Brain, Activity, Cpu, Zap, Shield, CheckCircle, Clock, Sparkles } from 'lucide-react';
import { fetchAgents } from '../services/api';
import { useData } from '../context/DataContext';

const AGENT_CONFIGS = [
  { icon: Activity, color: '#00F2FE', title: 'Compound Risk Detection Agent', tag: 'Agent 1' },
  { icon: Shield, color: '#00E676', title: 'Worker Safety Intelligence Agent', tag: 'Agent 2' },
  { icon: Cpu, color: '#FFB300', title: 'Predictive Maintenance Agent', tag: 'Agent 3' },
  { icon: Zap, color: '#FF3366', title: 'Emergency Response Orchestrator', tag: 'Agent 4' },
  { icon: CheckCircle, color: '#9D4EDD', title: 'Compliance Intelligence Agent', tag: 'Agent 5' },
];

export default function AICommandCenter() {
  const [agents, setAgents] = useState(null);
  const { agentStatuses } = useData();

  useEffect(() => {
    const load = () => fetchAgents().then(setAgents).catch(console.error);
    load();
    const interval = setInterval(load, 3000);
    return () => clearInterval(interval);
  }, []);

  const agentList = agentStatuses?.length ? agentStatuses : agents?.agents || [];

  return (
    <div className="space-y-8 select-none pb-8">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 glass-card p-6 border-l-4 border-l-[#9D4EDD]">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <span className="px-2.5 py-0.5 rounded-full bg-[rgba(157,78,221,0.15)] text-[#9D4EDD] text-[10px] font-bold tracking-widest uppercase border border-[rgba(157,78,221,0.3)]">
              MULTI-AGENT AI ARCHITECTURE
            </span>
          </div>
          <h1 className="text-2xl md:text-3xl font-extrabold text-white tracking-tight flex items-center gap-3">
            <Brain className="text-[#9D4EDD]" /> AI Command Center
          </h1>
        </div>
      </div>

      {/* Decision Engine Overview Header */}
      <div className="glass-card p-6 border border-[rgba(0,242,254,0.2)] glow-cyan relative overflow-hidden">
        <div className="flex items-center justify-between mb-4 pb-3 border-b border-[rgba(255,255,255,0.08)]">
          <div className="flex items-center gap-3">
            <div className="w-12 h-12 rounded-xl bg-gradient-to-br from-[#00F2FE] via-[#4FACFE] to-[#9D4EDD] p-[1.5px]">
              <div className="w-full h-full bg-[#070B14] rounded-[10.5px] flex items-center justify-center">
                <Brain size={24} className="text-[#00F2FE] animate-pulse" />
              </div>
            </div>
            <div>
              <h2 className="text-base font-extrabold text-white">Central AI Decision Engine</h2>
              <p className="text-xs text-[#94A3B8]">Orchestrating {agentList.length} Specialized AI Agents</p>
            </div>
          </div>
          <div className="flex items-center gap-2 px-3 py-1.5 rounded-full bg-[rgba(0,230,118,0.15)] border border-[rgba(0,230,118,0.3)]">
            <span className="w-2.5 h-2.5 rounded-full bg-[#00E676] animate-ping" />
            <span className="text-xs font-bold text-[#00E676]">ALL SYSTEMS ACTIVE</span>
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div className="p-4 rounded-xl bg-[rgba(255,255,255,0.02)] border border-[rgba(0,242,254,0.1)]">
            <span className="text-xs font-bold text-[#94A3B8] uppercase">Decision Cycles</span>
            <p className="text-2xl font-extrabold text-[#00F2FE] font-mono mt-1">#{agents?.decision_engine?.cycle_count || 0}</p>
          </div>
          <div className="p-4 rounded-xl bg-[rgba(255,255,255,0.02)] border border-[rgba(0,230,118,0.1)]">
            <span className="text-xs font-bold text-[#94A3B8] uppercase">Processing Latency</span>
            <p className="text-2xl font-extrabold text-[#00E676] font-mono mt-1">{agents?.decision_engine?.processing_time_ms?.toFixed(0) || 0}ms</p>
          </div>
          <div className="p-4 rounded-xl bg-[rgba(255,255,255,0.02)] border border-[rgba(157,78,221,0.1)]">
            <span className="text-xs font-bold text-[#94A3B8] uppercase">Active Modules</span>
            <p className="text-2xl font-extrabold text-[#9D4EDD] font-mono mt-1">{agentList.length} Agents</p>
          </div>
        </div>
      </div>

      {/* AI Agents Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {agentList.map((agent, i) => {
          const cfg = AGENT_CONFIGS[i % AGENT_CONFIGS.length];
          const Icon = cfg.icon;
          return (
            <motion.div
              key={agent.agent_id || i}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: i * 0.1 }}
              whileHover={{ y: -5 }}
              className="glass-card p-6 relative overflow-hidden flex flex-col justify-between"
            >
              <div className="absolute top-0 left-0 right-0 h-1" style={{ background: cfg.color }} />

              <div>
                <div className="flex items-start justify-between mb-4">
                  <div className="flex items-center gap-3">
                    <div
                      className="w-11 h-11 rounded-xl flex items-center justify-center"
                      style={{ background: `${cfg.color}20`, border: `1px solid ${cfg.color}40` }}
                    >
                      <Icon size={22} style={{ color: cfg.color }} />
                    </div>
                    <div>
                      <span className="text-[10px] font-bold px-2 py-0.5 rounded bg-[rgba(255,255,255,0.05)] text-[#94A3B8] uppercase">
                        {cfg.tag}
                      </span>
                      <h3 className="text-sm font-extrabold text-white mt-0.5">{agent.agent_name}</h3>
                    </div>
                  </div>
                  <span className="status-dot status-dot-active" />
                </div>

                {/* Agent Performance Metrics */}
                <div className="grid grid-cols-2 gap-3 mb-4">
                  <div className="p-3 rounded-xl bg-[rgba(255,255,255,0.02)] border border-[rgba(255,255,255,0.05)]">
                    <span className="text-[10px] font-bold text-[#94A3B8] uppercase">Confidence</span>
                    <p className="text-base font-extrabold font-mono mt-0.5" style={{ color: cfg.color }}>
                      {(agent.confidence * 100).toFixed(1)}%
                    </p>
                  </div>
                  <div className="p-3 rounded-xl bg-[rgba(255,255,255,0.02)] border border-[rgba(255,255,255,0.05)]">
                    <span className="text-[10px] font-bold text-[#94A3B8] uppercase">Latency</span>
                    <p className="text-base font-extrabold text-white font-mono mt-0.5">
                      {agent.processing_time_ms?.toFixed(0)}ms
                    </p>
                  </div>
                </div>

                {/* Last Decision Output */}
                <div className="p-3.5 rounded-xl bg-[rgba(255,255,255,0.02)] border border-[rgba(255,255,255,0.06)] mb-3">
                  <span className="text-[10px] font-bold text-[#94A3B8] uppercase flex items-center gap-1 mb-1">
                    <Clock size={12} /> Last AI Diagnostic
                  </span>
                  <p className="text-xs text-[#F1F5F9] font-medium leading-relaxed">
                    {agent.last_decision}
                  </p>
                </div>

                {/* Agent Recommendation */}
                <div className="p-3.5 rounded-xl bg-[rgba(0,242,254,0.06)] border border-[rgba(0,242,254,0.15)]">
                  <span className="text-[10px] font-extrabold text-[#00F2FE] uppercase block mb-1">
                    💡 AI Recommendation
                  </span>
                  <p className="text-xs text-[#94A3B8] font-medium">
                    {agent.recommendation}
                  </p>
                </div>
              </div>
            </motion.div>
          );
        })}
      </div>
    </div>
  );
}
