import React from "react";

interface JockeyLogoProps {
  className?: string;
}

/**
 * Custom EduAsk Pixel-Matrix Mark modeled directly on Jockey's horizontal-rect
 * matrix emblem (34x24 viewBox, height 1.43px, rx 0.42) — shaped as a sleek
 * forward-moving code-neural prism (<E/>).
 */
export const EduAskPixelMark: React.FC<JockeyLogoProps> = ({ className = "h-[22px] md:h-[26px] w-auto" }) => (
  <svg
    viewBox="0 0 34 24"
    fill="currentColor"
    xmlns="http://www.w3.org/2000/svg"
    aria-hidden="true"
    className={`shrink-0 ${className}`}
  >
    {/* Top crest */}
    <rect x="12" y="1" width="10" height="1.45" rx="0.42" />
    <rect x="8.5" y="3.5" width="6.2" height="1.45" rx="0.42" />
    <rect x="19.3" y="3.5" width="7.2" height="1.45" rx="0.42" />
    {/* Upper brackets */}
    <rect x="5" y="6" width="5.5" height="1.45" rx="0.42" />
    <rect x="13" y="6" width="8" height="1.45" rx="0.42" />
    <rect x="23.5" y="6" width="5.5" height="1.45" rx="0.42" />
    {/* Center core matrix */}
    <rect x="1.5" y="8.8" width="6.2" height="1.45" rx="0.42" />
    <rect x="10.2" y="8.8" width="13.6" height="1.45" rx="0.42" />
    <rect x="26.3" y="8.8" width="6.2" height="1.45" rx="0.42" />
    <rect x="0" y="11.3" width="4.8" height="1.45" rx="0.42" />
    <rect x="7.5" y="11.3" width="9.5" height="1.45" rx="0.42" />
    <rect x="19.5" y="11.3" width="7.2" height="1.45" rx="0.42" />
    <rect x="29.2" y="11.3" width="4.8" height="1.45" rx="0.42" />
    <rect x="1.8" y="13.8" width="5.8" height="1.45" rx="0.42" />
    <rect x="10.5" y="13.8" width="13" height="1.45" rx="0.42" />
    <rect x="26.4" y="13.8" width="5.8" height="1.45" rx="0.42" />
    {/* Lower brackets */}
    <rect x="5.2" y="16.4" width="6.4" height="1.45" rx="0.42" />
    <rect x="14.5" y="16.4" width="5" height="1.45" rx="0.42" />
    <rect x="22.4" y="16.4" width="6.4" height="1.45" rx="0.42" />
    <rect x="8.8" y="19" width="7.5" height="1.45" rx="0.42" />
    <rect x="18.6" y="19" width="6.6" height="1.45" rx="0.42" />
    <rect x="12.5" y="21.5" width="9" height="1.45" rx="0.42" />
  </svg>
);

/**
 * 12-ray minimal starburst glyph mirroring Jockey's Claude assistant indicator.
 */
export const StarburstGlyph: React.FC<{ size?: number; spinning?: boolean; className?: string }> = ({
  size = 18,
  spinning = false,
  className = "",
}) => (
  <svg
    width={size}
    height={size}
    viewBox="0 0 24 24"
    fill="none"
    stroke="currentColor"
    strokeWidth="2"
    strokeLinecap="round"
    aria-hidden="true"
    className={`shrink-0 ${spinning ? "animate-starburst" : ""} ${className}`}
  >
    {Array.from({ length: 12 }).map((_, i) => (
      <line
        key={i}
        x1="12"
        y1="2.5"
        x2="12"
        y2="7.2"
        transform={`rotate(${i * 30} 12 12)`}
      />
    ))}
  </svg>
);
