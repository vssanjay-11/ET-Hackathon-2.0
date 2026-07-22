import { motion } from 'framer-motion';
import { useEffect, useState, useRef } from 'react';

/**
 * Animated KPI Card with high-contrast panel design inspired by MotaAdmin (Reference Image 3)
 */
export default function KPICard({ title, value, suffix = '', icon, color = '#00E5FF', variant = 'standard', subtitle }) {
  const [displayValue, setDisplayValue] = useState(0);
  const prevValue = useRef(0);

  useEffect(() => {
    const numValue = typeof value === 'number' ? value : parseFloat(value) || 0;
    const startVal = prevValue.current;
    const diff = numValue - startVal;
    const duration = 600;
    const startTime = performance.now();

    function animate(currentTime) {
      const elapsed = currentTime - startTime;
      const progress = Math.min(elapsed / duration, 1);
      const eased = 1 - Math.pow(1 - progress, 3);
      setDisplayValue(startVal + diff * eased);

      if (progress < 1) requestAnimationFrame(animate);
      else prevValue.current = numValue;
    }

    requestAnimationFrame(animate);
  }, [value]);

  const formattedValue = typeof value === 'string' && isNaN(value) ? value :
    Number.isInteger(displayValue) ? Math.round(displayValue) : displayValue.toFixed(1);

  // Variant Styling (MotaAdmin Style Solid Accent vs Standard Dark Card)
  const isSolid = variant !== 'standard';
  const solidClass = variant === 'emerald' ? 'card-panel-accent-emerald' :
                     variant === 'cyan' ? 'card-panel-accent-cyan' :
                     variant === 'blue' ? 'card-panel-accent-blue' :
                     variant === 'purple' ? 'card-panel-accent-purple' : '';

  return (
    <motion.div
      whileHover={{ y: -4, scale: 1.02 }}
      transition={{ type: 'spring', stiffness: 300, damping: 20 }}
      className={`p-6 rounded-2xl select-none cursor-pointer relative overflow-hidden group ${
        isSolid ? solidClass : 'card-panel'
      }`}
    >
      <div className="flex items-start justify-between mb-4">
        <div
          className={`w-12 h-12 rounded-xl flex items-center justify-center shadow-md transition-transform group-hover:scale-110 ${
            isSolid ? 'bg-white/20 text-white' : 'bg-[#19274D] border border-[rgba(41,121,255,0.2)]'
          }`}
          style={{ color: isSolid ? '#FFFFFF' : color }}
        >
          {icon}
        </div>

        <span className={`text-[10px] font-extrabold uppercase px-2.5 py-1 rounded-md tracking-wider ${
          isSolid ? 'bg-black/20 text-white' : 'bg-[#19274D] text-[#00E5FF] border border-[rgba(0,229,255,0.2)]'
        }`}>
          LIVE
        </span>
      </div>

      <div className={`text-3xl font-extrabold font-mono tracking-tight flex items-baseline gap-1 mb-1 ${
        isSolid ? 'text-[#070B1A]' : 'text-white'
      }`}>
        <span style={{ color: isSolid ? (variant === 'cyan' || variant === 'emerald' ? '#070B1A' : '#FFFFFF') : '#FFFFFF' }}>
          {formattedValue}
        </span>
        <span className={`text-base font-semibold ${isSolid ? 'opacity-80' : 'text-[#94A3B8]'}`}>
          {suffix}
        </span>
      </div>

      <div className={`text-xs font-bold uppercase tracking-wider ${
        isSolid ? (variant === 'cyan' || variant === 'emerald' ? 'text-[#070B1A]/80' : 'text-white/80') : 'text-[#94A3B8]'
      }`}>
        {title}
      </div>

      {subtitle && (
        <div className={`text-[11px] font-medium mt-1 ${
          isSolid ? (variant === 'cyan' || variant === 'emerald' ? 'text-[#070B1A]/70' : 'text-white/70') : 'text-[#64748B]'
        }`}>
          {subtitle}
        </div>
      )}
    </motion.div>
  );
}
