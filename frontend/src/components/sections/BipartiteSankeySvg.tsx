import React, { useMemo, useState } from "react";
import type { QualityLabel } from "../../types/eduask";
import { LAYMAN_LABELS } from "../../lib/qualityLabels";

interface BipartiteSankeySvgProps {
  confusionMatrix: number[][];
  modelTitle: string;
}

const LABELS: QualityLabel[] = ["LQ_CLOSE", "LQ_EDIT", "HQ"];
const COLORS: Record<QualityLabel, string> = {
  LQ_CLOSE: "#E5533D",
  LQ_EDIT: "#D97706",
  HQ: "#22A06B",
};

/**
 * Alur ketepatan tebakan AI pada 15.000 soal ujian (Nilai Asli -> Tebakan AI)
 * dengan label ramah pengguna awam.
 */
export const BipartiteSankeySvg: React.FC<BipartiteSankeySvgProps> = ({
  confusionMatrix,
  modelTitle,
}) => {
  const [hovered, setHovered] = useState<string | null>(null);

  const layout = useMemo(() => {
    const W = 740;
    const H = 310;
    const padY = 26;
    const gap = 16;
    const nodeW = 18;
    const leftX = 160;
    const rightX = W - 160 - nodeW;
    const usableH = H - padY * 2 - gap * 2;

    const rowTotals = confusionMatrix.map((row) => row.reduce((a, b) => a + b, 0));
    const colTotals = [0, 1, 2].map((j) =>
      confusionMatrix.reduce((sum, row) => sum + (row[j] || 0), 0)
    );
    const grandTotal = rowTotals.reduce((a, b) => a + b, 0) || 1;

    let curY = padY;
    const leftNodes = LABELS.map((lbl, i) => {
      const h = (rowTotals[i] / grandTotal) * usableH;
      const node = { lbl, total: rowTotals[i], y: curY, h, offset: curY };
      curY += h + gap;
      return node;
    });

    curY = padY;
    const rightNodes = LABELS.map((lbl, j) => {
      const h = (colTotals[j] / grandTotal) * usableH;
      const node = { lbl, total: colTotals[j], y: curY, h, offset: curY };
      curY += h + gap;
      return node;
    });

    const links: {
      id: string;
      from: QualityLabel;
      to: QualityLabel;
      val: number;
      pctOfTrue: number;
      correct: boolean;
      path: string;
    }[] = [];

    for (let i = 0; i < 3; i++) {
      for (let j = 0; j < 3; j++) {
        const val = confusionMatrix[i]?.[j] || 0;
        if (val <= 0) continue;
        const lh = (val / grandTotal) * usableH;
        const rh = (val / grandTotal) * usableH;
        const y0Top = leftNodes[i].offset;
        const y0Bot = y0Top + lh;
        leftNodes[i].offset = y0Bot;

        const y1Top = rightNodes[j].offset;
        const y1Bot = y1Top + rh;
        rightNodes[j].offset = y1Bot;

        const x0 = leftX + nodeW;
        const x1 = rightX;
        const midX = (x0 + x1) / 2;

        const path = [
          `M ${x0} ${y0Top}`,
          `C ${midX} ${y0Top}, ${midX} ${y1Top}, ${x1} ${y1Top}`,
          `L ${x1} ${y1Bot}`,
          `C ${midX} ${y1Bot}, ${midX} ${y0Bot}, ${x0} ${y0Bot}`,
          "Z",
        ].join(" ");

        links.push({
          id: `${i}-${j}`,
          from: LABELS[i],
          to: LABELS[j],
          val,
          pctOfTrue: (val / (rowTotals[i] || 1)) * 100,
          correct: i === j,
          path,
        });
      }
    }

    return { W, H, leftX, rightX, nodeW, leftNodes, rightNodes, links };
  }, [confusionMatrix]);

  const activeLink = layout.links.find((l) => l.id === hovered) || null;

  return (
    <div className="space-y-4">
      <div className="bg-white rounded-[14px] p-4 border border-[#E5E7EB]">
        <div className="flex items-center justify-between flex-wrap gap-2 mb-2">
          <div className="font-mono-tech text-[11px] font-bold uppercase tracking-[0.05em] text-[#1D1C1B]">
            ALUR TEBAKAN 15.000 SOAL UJIAN — {modelTitle}
          </div>
          <div className="font-mono-tech text-[11px] text-[#525252]">
            {activeLink ? (
              <span className="px-2 py-0.5 rounded bg-[#1D1C1B] text-white">
                Asli {LAYMAN_LABELS[activeLink.from].short} → Ditebak{" "}
                {LAYMAN_LABELS[activeLink.to].short}:{" "}
                <strong>{activeLink.val.toLocaleString()} soal</strong> ({activeLink.pctOfTrue.toFixed(1)}%)
              </span>
            ) : (
              "Arahkan kursor atau klik pita untuk melihat jumlah soalnya"
            )}
          </div>
        </div>

        <svg
          viewBox={`0 0 ${layout.W} ${layout.H}`}
          className="w-full h-auto max-h-[340px]"
          role="img"
          aria-label={`Alur ketepatan tebakan ${modelTitle}`}
        >
          {layout.links.map((lk) => {
            const isActive = hovered === lk.id;
            const dimmed = hovered !== null && !isActive;
            const baseOpacity = lk.correct ? 0.44 : 0.22;
            return (
              <path
                key={lk.id}
                d={lk.path}
                fill={COLORS[lk.from]}
                fillOpacity={isActive ? 0.8 : dimmed ? 0.09 : baseOpacity}
                stroke={isActive ? "#1D1C1B" : "none"}
                strokeWidth={1.1}
                pointerEvents="all"
                className="transition-[fill-opacity] duration-150 cursor-pointer"
                onMouseEnter={() => setHovered(lk.id)}
                onMouseMove={() => hovered !== lk.id && setHovered(lk.id)}
                onClick={() => setHovered(isActive ? null : lk.id)}
                onMouseLeave={() => setHovered(null)}
              />
            );
          })}

          {layout.leftNodes.map((n) => (
            <g key={`L-${n.lbl}`}>
              <rect
                x={layout.leftX}
                y={n.y}
                width={layout.nodeW}
                height={n.h}
                fill={COLORS[n.lbl]}
                stroke="#1D1C1B"
                strokeWidth="1"
              />
              <text
                x={layout.leftX - 10}
                y={n.y + n.h / 2 - 4}
                textAnchor="end"
                fill="#1D1C1B"
                fontSize="11.5"
                fontWeight="700"
                fontFamily="Geist Mono, monospace"
              >
                Asli · {LAYMAN_LABELS[n.lbl].short}
              </text>
              <text
                x={layout.leftX - 10}
                y={n.y + n.h / 2 + 11}
                textAnchor="end"
                fill="#525252"
                fontSize="10.5"
                fontFamily="Geist Mono, monospace"
              >
                {n.total.toLocaleString()} soal
              </text>
            </g>
          ))}

          {layout.rightNodes.map((n) => (
            <g key={`R-${n.lbl}`}>
              <rect
                x={layout.rightX}
                y={n.y}
                width={layout.nodeW}
                height={n.h}
                fill={COLORS[n.lbl]}
                stroke="#1D1C1B"
                strokeWidth="1"
              />
              <text
                x={layout.rightX + layout.nodeW + 10}
                y={n.y + n.h / 2 - 4}
                textAnchor="start"
                fill="#1D1C1B"
                fontSize="11.5"
                fontWeight="700"
                fontFamily="Geist Mono, monospace"
              >
                Tebak · {LAYMAN_LABELS[n.lbl].short}
              </text>
              <text
                x={layout.rightX + layout.nodeW + 10}
                y={n.y + n.h / 2 + 11}
                textAnchor="start"
                fill="#525252"
                fontSize="10.5"
                fontFamily="Geist Mono, monospace"
              >
                {n.total.toLocaleString()} soal
              </text>
            </g>
          ))}
        </svg>
      </div>

      {/* Tabel Angka Ketepatan (Hijau = Tebakan Benar) */}
      <div className="overflow-x-auto bg-white border border-[#E5E7EB] rounded-[12px]">
        <table className="w-full text-left border-collapse font-mono-tech text-[12px]">
          <thead>
            <tr className="bg-[#FAF9F7] border-b border-[#E5E7EB] text-[#525252]">
              <th className="py-2.5 px-3">Nilai Asli \ Tebakan AI</th>
              {LABELS.map((l) => (
                <th key={l} className="py-2.5 px-3 text-right">
                  Tebak: {LAYMAN_LABELS[l].short}
                </th>
              ))}
            </tr>
          </thead>
          <tbody className="divide-y divide-[#ECEEF2]">
            {LABELS.map((rowLbl, i) => (
              <tr key={rowLbl}>
                <td className="py-2.5 px-3 font-bold text-[#1D1C1B]">
                  Asli: {LAYMAN_LABELS[rowLbl].short}
                </td>
                {LABELS.map((colLbl, j) => {
                  const v = confusionMatrix[i]?.[j] || 0;
                  const diag = i === j;
                  return (
                    <td
                      key={colLbl}
                      className={`py-2.5 px-3 text-right ${
                        diag ? "bg-[#E9FBE0] text-[#1C6B1C] font-bold" : "text-[#525252]"
                      }`}
                    >
                      {v.toLocaleString()}
                    </td>
                  );
                })}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};
