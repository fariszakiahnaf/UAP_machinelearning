import React from "react";
import { ArrowUpRight } from "lucide-react";

interface JockeyButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: "primary-dark" | "outline-dark" | "primary-light" | "outline-light";
  arrow?: boolean;
  children: React.ReactNode;
}

/**
 * Exact Jockey CTA Button Geometry:
 * h-[44px] (satisfies WCAG/ui-ux-pro-max 44px touch target!), px-[16px],
 * rounded-[14px], 16px font-weight 400, 150ms ease-out, active:scale-[0.97].
 */
export const JockeyButton: React.FC<JockeyButtonProps> = ({
  variant = "primary-dark",
  arrow = true,
  children,
  className = "",
  ...rest
}) => {
  const styles: Record<NonNullable<JockeyButtonProps["variant"]>, string> = {
    "primary-dark":
      "bg-white text-black hover:bg-white/90 active:bg-white/85 focus-ring-dark",
    "outline-dark":
      "bg-transparent text-white border border-white hover:bg-white/[0.08] active:bg-white/[0.12] focus-ring-dark",
    "primary-light":
      "bg-[#141414] text-white hover:bg-black/85 active:bg-black/75 focus-ring-light",
    "outline-light":
      "bg-white text-[#1D1C1B] border border-[#1D1C1B] hover:bg-black/[0.04] active:bg-black/[0.08] focus-ring-light",
  };

  return (
    <button
      type="button"
      className={`inline-flex items-center justify-center gap-2 h-[44px] px-[16px] rounded-[14px] text-[15.5px] font-normal leading-[24px] tracking-[0em] whitespace-nowrap shrink-0 select-none cursor-pointer transition-[background-color,transform,border-color,color] duration-150 ease-out active:scale-[0.97] disabled:opacity-45 disabled:cursor-not-allowed ${styles[variant]} ${className}`}
      {...rest}
    >
      <span>{children}</span>
      {arrow && <ArrowUpRight className="w-4 h-4 shrink-0" strokeWidth={1.65} aria-hidden="true" />}
    </button>
  );
};
