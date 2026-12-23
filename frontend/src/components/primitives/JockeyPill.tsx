import React from "react";

interface JockeyPillProps {
  children: React.ReactNode;
  variant?: "dark" | "light";
  className?: string;
}

/**
 * Exact Jockey Eyebrow Tag Pill:
 * h-[24px], rounded-[7px], px-[6px], 12px uppercase, tracking 0.02em, 1px hairline border.
 * Never wraps onto 2 lines (whitespace-nowrap shrink-0 per ui-ux-pro-max).
 */
export const JockeyPill: React.FC<JockeyPillProps> = ({
  children,
  variant = "dark",
  className = "",
}) => {
  const palette =
    variant === "light"
      ? "border-[#1D1C1B] text-[#1D1C1B]"
      : "border-[#F4F3F3]/85 text-[#F4F3F3]";

  return (
    <span
      className={`inline-flex items-center justify-center h-[24px] rounded-[7px] px-[7px] text-[11.5px] font-normal uppercase tracking-[0.03em] leading-none border bg-transparent whitespace-nowrap shrink-0 ${palette} ${className}`}
    >
      {children}
    </span>
  );
};
