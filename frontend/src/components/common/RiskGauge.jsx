import { motion } from 'framer-motion';

/**
 * Animated SVG radial gauge showing risk level with vibrant neon glow and color transitions.
 */
export default function RiskGauge({ score = 0, level = 'low', size = 170 }) {
  const radius = (size - 24) / 2;
  const circumference = 2 * Math.PI * radius;
  const progress = (score / 100) * circumference;

  const colors = {
    low: '#00E676',
    medium: '#FFB300',
    high: '#FF9100',
    critical: '#FF3366',
  };

  const color = colors[level] || colors.low;

  return (
    <div className="flex flex-col items-center gap-3">
      <div className="relative" style={{ width: size, height: size }}>
        <svg width={size} height={size} className="-rotate-90">
          {/* Background circle track */}
          <circle
            cx={size / 2}
            cy={size / 2}
            r={radius}
            fill="none"
            stroke="rgba(255,255,255,0.05)"
            strokeWidth="10"
          />
          {/* Outer Ring Glow */}
          <circle
            cx={size / 2}
            cy={size / 2}
            r={radius}
            fill="none"
            stroke={color}
            strokeWidth="2"
            opacity="0.2"
            strokeDasharray="4 8"
          />
          {/* Progress Arc */}
          <motion.circle
            cx={size / 2}
            cy={size / 2}
            r={radius}
            fill="none"
            stroke={color}
            strokeWidth="10"
            strokeLinecap="round"
            strokeDasharray={circumference}
            initial={{ strokeDashoffset: circumference }}
            animate={{ strokeDashoffset: circumference - progress }}
            transition={{ duration: 1.2, ease: [0.34, 1.56, 0.64, 1] }}
            style={{ filter: `drop-shadow(0 0 10px ${color})` }}
          />
        </svg>

        {/* Center Display */}
        <div className="absolute inset-0 flex flex-col items-center justify-center">
          <motion.span
            key={score}
            initial={{ scale: 0.7, opacity: 0 }}
            animate={{ scale: 1, opacity: 1 }}
            className="text-4xl font-extrabold font-mono tracking-tight"
            style={{ color, textShadow: `0 0 20px ${color}60` }}
          >
            {Math.round(score)}
          </motion.span>
          <span className="text-[10px] text-[#94A3B8] uppercase font-bold tracking-widest mt-0.5">
            Plant Risk Score
          </span>
        </div>
      </div>

      <span className={`badge badge-${level}`}>{level?.toUpperCase()} RISK</span>
    </div>
  );
}
