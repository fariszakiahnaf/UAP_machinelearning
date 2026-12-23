import React from "react";

interface ArBracketHighlightProps {
  label: string;
  children: React.ReactNode;
  className?: string;
}

/**
 * Exact Jockey AR Computer-Vision Corner-Bracket Overlay (from Marketing Teams card):
 * White L-shaped corner brackets framing a critical code/traceback line +
 * solid white #FFFFFF top-left micro pill (9px, #000 text, 0.12em tracking, rounded-[4px]).
 */
export const ArBracketHighlight: React.FC<ArBracketHighlightProps> = ({
  label,
  children,
  className = "",
}) => {
  return (
    <div className={`relative p-2.5 ${className}`}>
      {/* Solid White Anchor Pill */}
      <span
        className="absolute -top-[21px] left-0 bg-white text-black rounded-[4px] px-[6px] py-[2px] font-mono-tech text-[9px] font-medium uppercase tracking-[0.12em] leading-none whitespace-nowrap shadow-sm"
      >
        {label}
      </span>

      {/* 4 L-shaped white brackets */}
      <span aria-hidden="true" className="pointer-events-none absolute top-0 left-0 w-3 h-3 border-t-[1.5px] border-l-[1.5px] border-white" />
      <span aria-hidden="true" className="pointer-events-none absolute top-0 right-0 w-3 h-3 border-t-[1.5px] border-r-[1.5px] border-white" />
      <span aria-hidden="true" className="pointer-events-none absolute bottom-0 left-0 w-3 h-3 border-b-[1.5px] border-l-[1.5px] border-white" />
      <span aria-hidden="true" className="pointer-events-none absolute bottom-0 right-0 w-3 h-3 border-b-[1.5px] border-r-[1.5px] border-white" />

      {children}
    </div>
  );
};
