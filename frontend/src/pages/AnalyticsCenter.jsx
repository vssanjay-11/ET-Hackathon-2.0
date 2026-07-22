import { useEffect, useState } from 'react';
import { motion } from 'framer-motion';
import { BarChart3, TrendingUp, Radio, Cpu, Users, ShieldAlert, Activity } from 'lucide-react';
import { AreaChart, Area, LineChart, Line, BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from 'recharts';
import { fetchAnalytics } from '../services/api';

const chartTooltipStyle = {
  background: '#0D1526',
  border: '1px solid rgba(0,242,254,0.3)',
  borderRadius: 12,
  fontSize: 11,
  color: '#F1F5F9',
  boxShadow: '0 10px 30px rgba(0,0,0,0.5)',
};

function ChartCard({ title, icon: Icon, color = '#00F2FE', children, className = '' }) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className={`glass-card p-6 ${className}`}
    >
      <div className="flex items-center justify-between border-b border-[rgba(255,255,255,0.06)] pb-3 mb-4">
        <h3 className="text-xs font-extrabold text-[#94A3B8] uppercase tracking-wider flex items-center gap-2">
          {Icon && <Icon size={16} style={{ color }} />} {title}
        </h3>
        <span className="text-[10px] font-mono font-bold text-[#64748B] bg-[rgba(255,255,255,0.03)] px-2 py-0.5 rounded">
          REAL-TIME TELEMETRY
        </span>
      </div>
      <ResponsiveContainer width="100%" height={220}>
        {children}
      </ResponsiveContainer>
    </motion.div>
  );
}

export default function AnalyticsCenter() {
  const [data, setData] = useState(null);

  useEffect(() => {
    const load = () => fetchAnalytics().then(setData).catch(console.error);
    load();
    const interval = setInterval(load, 3000);
    return () => clearInterval(interval);
  }, []);

  const gradient = (id, color) => (
    <defs>
      <linearGradient id={id} x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stopColor={color} stopOpacity={0.45} />
        <stop offset="100%" stopColor={color} stopOpacity={0} />
      </linearGradient>
    </defs>
  );

  return (
    <div className="space-y-8 select-none pb-8">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 glass-card p-6 border-l-4 border-l-[#3A86EF]">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <span className="px-2.5 py-0.5 rounded-full bg-[rgba(58,134,239,0.15)] text-[#3A86EF] text-[10px] font-bold tracking-widest uppercase border border-[rgba(58,134,239,0.3)]">
              HISTORICAL TELEMETRY & TREND ANALYSIS
            </span>
          </div>
          <h1 className="text-2xl md:text-3xl font-extrabold text-white tracking-tight flex items-center gap-3">
            <BarChart3 className="text-[#3A86EF]" /> Analytics Center
          </h1>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {/* Gas Trend */}
        <ChartCard title="Gas Concentration Telemetry (ppm)" icon={Activity} color="#FF3366">
          <AreaChart data={data?.gas_trend || []}>
            {gradient('gasGrad', '#FF3366')}
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,242,254,0.06)" />
            <XAxis dataKey="time" tick={{ fontSize: 10, fill: '#64748B' }} axisLine={false} tickLine={false} interval="preserveStartEnd" />
            <YAxis tick={{ fontSize: 10, fill: '#64748B' }} axisLine={false} tickLine={false} width={32} />
            <Tooltip contentStyle={chartTooltipStyle} />
            <Area type="monotone" dataKey="value" stroke="#FF3366" fill="url(#gasGrad)" strokeWidth={2.5} dot={false} name="Gas (ppm)" />
          </AreaChart>
        </ChartCard>

        {/* Temperature Trend */}
        <ChartCard title="Ambient Temperature (°C)" icon={TrendingUp} color="#FFB300">
          <AreaChart data={data?.temperature_trend || []}>
            {gradient('tempGrad', '#FFB300')}
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,242,254,0.06)" />
            <XAxis dataKey="time" tick={{ fontSize: 10, fill: '#64748B' }} axisLine={false} tickLine={false} interval="preserveStartEnd" />
            <YAxis tick={{ fontSize: 10, fill: '#64748B' }} axisLine={false} tickLine={false} width={32} />
            <Tooltip contentStyle={chartTooltipStyle} />
            <Area type="monotone" dataKey="value" stroke="#FFB300" fill="url(#tempGrad)" strokeWidth={2.5} dot={false} name="Temp (°C)" />
          </AreaChart>
        </ChartCard>

        {/* Humidity Trend */}
        <ChartCard title="Relative Humidity (%RH)" icon={Activity} color="#00F2FE">
          <AreaChart data={data?.humidity_trend || []}>
            {gradient('humGrad', '#00F2FE')}
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,242,254,0.06)" />
            <XAxis dataKey="time" tick={{ fontSize: 10, fill: '#64748B' }} axisLine={false} tickLine={false} interval="preserveStartEnd" />
            <YAxis tick={{ fontSize: 10, fill: '#64748B' }} axisLine={false} tickLine={false} width={32} />
            <Tooltip contentStyle={chartTooltipStyle} />
            <Area type="monotone" dataKey="value" stroke="#00F2FE" fill="url(#humGrad)" strokeWidth={2.5} dot={false} name="Humidity (%)" />
          </AreaChart>
        </ChartCard>

        {/* Equipment Health */}
        <ChartCard title="Equipment Health Index (%)" icon={Cpu} color="#00E676">
          <AreaChart data={data?.equipment_health_trend || []}>
            {gradient('eqGrad', '#00E676')}
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,242,254,0.06)" />
            <XAxis dataKey="time" tick={{ fontSize: 10, fill: '#64748B' }} axisLine={false} tickLine={false} interval="preserveStartEnd" />
            <YAxis tick={{ fontSize: 10, fill: '#64748B' }} axisLine={false} tickLine={false} width={32} domain={[0, 100]} />
            <Tooltip contentStyle={chartTooltipStyle} />
            <Area type="monotone" dataKey="value" stroke="#00E676" fill="url(#eqGrad)" strokeWidth={2.5} dot={false} name="Health (%)" />
          </AreaChart>
        </ChartCard>

        {/* Overall Risk Trend */}
        <ChartCard title="Overall AI Risk Fusion Index" icon={ShieldAlert} color="#FF3366">
          <LineChart data={data?.risk_trend || []}>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,242,254,0.06)" />
            <XAxis dataKey="time" tick={{ fontSize: 10, fill: '#64748B' }} axisLine={false} tickLine={false} interval="preserveStartEnd" />
            <YAxis tick={{ fontSize: 10, fill: '#64748B' }} axisLine={false} tickLine={false} width={32} domain={[0, 100]} />
            <Tooltip contentStyle={chartTooltipStyle} />
            <Line type="monotone" dataKey="value" stroke="#FF3366" strokeWidth={3} dot={false} name="Risk Score" />
          </LineChart>
        </ChartCard>

        {/* Worker Safety Risk */}
        <ChartCard title="Worker Safety Risk Score" icon={Users} color="#9D4EDD">
          <AreaChart data={data?.worker_safety_trend || []}>
            {gradient('wsGrad', '#9D4EDD')}
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,242,254,0.06)" />
            <XAxis dataKey="time" tick={{ fontSize: 10, fill: '#64748B' }} axisLine={false} tickLine={false} interval="preserveStartEnd" />
            <YAxis tick={{ fontSize: 10, fill: '#64748B' }} axisLine={false} tickLine={false} width={32} />
            <Tooltip contentStyle={chartTooltipStyle} />
            <Area type="monotone" dataKey="value" stroke="#9D4EDD" fill="url(#wsGrad)" strokeWidth={2.5} dot={false} name="Worker Risk" />
          </AreaChart>
        </ChartCard>

        {/* Sensor Health Bar */}
        <ChartCard title="Online Industrial Sensors Count" icon={Radio} color="#00F2FE" className="md:col-span-2">
          <BarChart data={data?.sensor_health_trend || []}>
            <CartesianGrid strokeDasharray="3 3" stroke="rgba(0,242,254,0.06)" />
            <XAxis dataKey="time" tick={{ fontSize: 10, fill: '#64748B' }} axisLine={false} tickLine={false} interval="preserveStartEnd" />
            <YAxis tick={{ fontSize: 10, fill: '#64748B' }} axisLine={false} tickLine={false} width={32} />
            <Tooltip contentStyle={chartTooltipStyle} />
            <Bar dataKey="value" fill="#00F2FE" opacity={0.8} radius={[6, 6, 0, 0]} name="Online Sensors" />
          </BarChart>
        </ChartCard>
      </div>
    </div>
  );
}
