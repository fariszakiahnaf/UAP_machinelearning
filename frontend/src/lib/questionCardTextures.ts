import * as THREE from "three";
import type { QualityLabel } from "../types/eduask";

export interface QuestionTileSeed {
  id: string;
  label: QualityLabel;
  tag: string;
  title: string;
  code: string[];
  score: string;
}

export const HERO_TEXT_TILES: QuestionTileSeed[] = [
  {
    id: "CONTOH #01",
    label: "HQ",
    tag: "python · pandas",
    title: "Error ImportError saat pakai pd.read_html padahal html5lib sudah terpasang",
    code: ["import pandas as pd", "pd.read_html(url)", "ImportError: html5lib not found"],
    score: "BAGUS · 96.7%",
  },
  {
    id: "CONTOH #02",
    label: "HQ",
    tag: "react-native · api",
    title: "Request POST lewat Fetch di React Native gagal: Network Request Failed",
    code: ["fetch('http://10.0.2.2:8000', {", "  method: 'post', body: json", "}) // TypeError: Network failed"],
    score: "DistilBERT · 96.8%",
  },
  {
    id: "CONTOH #03",
    label: "LQ_EDIT",
    tag: "sql · database",
    title: "Cara ambil data anak dari 4 tabel SQL sekaligus berdasarkan ID induk",
    code: ["select * from System, Set", "select * from Item, Versions", "-- belum ada contoh struktur & JOIN"],
    score: "PERLU EDIT · 94%",
  },
  {
    id: "CONTOH #04",
    label: "LQ_CLOSE",
    tag: "python · list",
    title: "Cara mencetak isi list sesuai urutan tertentu?",
    code: ["lt = ['7,777.7', '777.7']", "Tolong bantu gimana caranya?", "// tidak ada kode usaha & error"],
    score: "KURANG JELAS · 57%",
  },
  {
    id: "CONTOH #05",
    label: "HQ",
    tag: "ruby · operator",
    title: "Kenapa operator aman (&.) di Ruby mengembalikan nil pada kondisi ini?",
    code: ["nil.nil?   # => true", "nil&.nil?  # => nil", "# contoh kasus singkat & jelas"],
    score: "BAGUS · 87.9%",
  },
  {
    id: "CONTOH #06",
    label: "HQ",
    tag: "python · opencv",
    title: "Menyimpan foto dari kamera webcam saat tombol ditekan pakai OpenCV",
    code: ["cam = cv2.VideoCapture(0)", "ret, img = cam.read()", "cv2.imwrite('frame.png', img)"],
    score: "BAGUS · 89.4%",
  },
  {
    id: "CONTOH #07",
    label: "LQ_EDIT",
    tag: "c# · perulangan",
    title: "Program mencari bilangan prima sampai 100 berhenti di angka 5",
    code: ["// hanya muncul 1, 2, dan 5", "for (int i = 2; i < 100; i++)", "// kode pembagi belum lengkap"],
    score: "PERLU EDIT · 83%",
  },
  {
    id: "CONTOH #08",
    label: "LQ_CLOSE",
    tag: "php · mysql",
    title: "Tidak bisa update tanggal ke MySQL hasilnya selalu kosong",
    code: ["$time = date('Y-m-d H:i:s');", "mtquery('UPDATE table SET...')", "// pesan error SQL tidak dilampirkan"],
    score: "KURANG JELAS · 65%",
  },
  {
    id: "DATA BERSIH",
    label: "HQ",
    tag: "60.000 soal asli",
    title: "Tag HTML dibersihkan agar AI benar-benar membaca isi pertanyaan",
    code: ["Sisa tag HTML: 100% -> 4.32%", "Kode seperti vector<int> aman", "60.000 data asli Stack Overflow"],
    score: "DATA ADIL · ASLI",
  },
  {
    id: "ALASAN · LIME",
    label: "HQ",
    tag: "penjelasan kata",
    title: "LIME menyorot kata yang membuat pertanyaan dinilai bagus atau kurang jelas",
    code: ["+0.24  importerror (nilai naik)", "+0.19  html5lib    (nilai naik)", "-0.21  urgent      (nilai turun)"],
    score: "LIME · TRANSPARAN",
  },
  {
    id: "HASIL UJI 15K",
    label: "HQ",
    tag: "Bi-LSTM vs DistilBERT",
    title: "DistilBERT lebih akurat, sedangkan Bi-LSTM 11,9x lebih cepat",
    code: ["DistilBERT: 75.34% akurat", "Bi-LSTM:    71.54% (0.018 dtk)", "Diujikan pada 15.000 soal nyata"],
    score: "TERUJI · 15.000",
  },
  {
    id: "CONTOH REVISI",
    label: "HQ",
    tag: "kelengkapan 100/100",
    title: "Sesudah ditambah kode & error, nilai naik dari Kurang Jelas jadi Bagus",
    code: ["s = pd.Series(['7,777.7'])", "s.astype(float) # ValueError", "Kurang Jelas 57% -> Bagus 93%"],
    score: "SKOR · 100/100",
  },
];

const ACCENT_BY_LABEL: Record<QualityLabel, { glow: string; badgeBg: string; badgeFg: string }> = {
  HQ: { glow: "rgba(166, 239, 128, 0.24)", badgeBg: "rgba(166, 239, 128, 0.16)", badgeFg: "#A6EF80" },
  LQ_EDIT: { glow: "rgba(255, 207, 156, 0.24)", badgeBg: "rgba(255, 207, 156, 0.16)", badgeFg: "#FFCF9C" },
  LQ_CLOSE: { glow: "rgba(255, 92, 62, 0.26)", badgeBg: "rgba(255, 92, 62, 0.18)", badgeFg: "#FF7A59" },
};

function drawRoundedRect(
  ctx: CanvasRenderingContext2D,
  x: number,
  y: number,
  w: number,
  h: number,
  r: number
) {
  ctx.beginPath();
  ctx.moveTo(x + r, y);
  ctx.lineTo(x + w - r, y);
  ctx.quadraticCurveTo(x + w, y, x + w, y + r);
  ctx.lineTo(x + w, y + h - r);
  ctx.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  ctx.lineTo(x + r, y + h);
  ctx.quadraticCurveTo(x, y + h, x, y + h - r);
  ctx.lineTo(x, y + r);
  ctx.quadraticCurveTo(x, y, x + r, y);
  ctx.closePath();
}

function wrapLines(ctx: CanvasRenderingContext2D, text: string, maxW: number, maxLines: number): string[] {
  const words = text.split(" ");
  const lines: string[] = [];
  let line = "";
  for (const word of words) {
    const test = line ? `${line} ${word}` : word;
    if (ctx.measureText(test).width > maxW && line) {
      lines.push(line);
      line = word;
      if (lines.length === maxLines - 1) break;
    } else {
      line = test;
    }
  }
  if (line) lines.push(line);
  return lines.slice(0, maxLines);
}

/**
 * Generates a VRAM-efficient shared pool of 12 crisp 512x320 THREE.CanvasTextures
 * (100% Text & Code Cards in clear Bahasa Indonesia for everyday users).
 */
export function buildQuestionTexturePool(
  variant: "dark" | "light" | "heatmap"
): THREE.CanvasTexture[] {
  return HERO_TEXT_TILES.map((seed, idx) => {
    const canvas = document.createElement("canvas");
    const W = 512;
    const H = 320;
    canvas.width = W;
    canvas.height = H;
    const ctx = canvas.getContext("2d");
    if (!ctx) return new THREE.CanvasTexture(canvas);

    const acc = ACCENT_BY_LABEL[seed.label];

    drawRoundedRect(ctx, 2, 2, W - 4, H - 4, 24);
    ctx.save();
    ctx.clip();

    if (variant === "heatmap") {
      const grad = ctx.createLinearGradient(0, 0, W, H);
      if (idx % 3 === 0) {
        grad.addColorStop(0, "#A6EF80");
        grad.addColorStop(0.55, "#FFCF9C");
        grad.addColorStop(1, "#FF8FBF");
      } else if (idx % 3 === 1) {
        grad.addColorStop(0, "#FF8FBF");
        grad.addColorStop(0.5, "#FFCF9C");
        grad.addColorStop(1, "#A6EF80");
      } else {
        grad.addColorStop(0, "#FFCF9C");
        grad.addColorStop(0.55, "#FF8FBF");
        grad.addColorStop(1, "#A6EF80");
      }
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, W, H);
      ctx.fillStyle = "rgba(255, 255, 255, 0.22)";
      ctx.fillRect(0, 0, W, H);
    } else if (variant === "light") {
      ctx.fillStyle = "#F5F5F4";
      ctx.fillRect(0, 0, W, H);
      const topGlow = ctx.createRadialGradient(80, 20, 10, 80, 20, 280);
      topGlow.addColorStop(0, acc.glow);
      topGlow.addColorStop(1, "rgba(245,245,244,0)");
      ctx.fillStyle = topGlow;
      ctx.fillRect(0, 0, W, H);
    } else {
      ctx.fillStyle = "#111110";
      ctx.fillRect(0, 0, W, H);
      const topGlow = ctx.createRadialGradient(110, 10, 12, 110, 10, 320);
      topGlow.addColorStop(0, acc.glow);
      topGlow.addColorStop(1, "rgba(17,17,16,0)");
      ctx.fillStyle = topGlow;
      ctx.fillRect(0, 0, W, H);
    }

    const isLightBg = variant !== "dark";
    const fgMain = isLightBg ? "#1D1C1B" : "#F5F5F4";
    const fgSub = isLightBg ? "rgba(29,28,27,0.68)" : "#A3A3A3";

    ctx.fillStyle = variant === "heatmap" ? "#1D1C1B" : isLightBg ? "#1D1C1B" : acc.badgeFg;
    ctx.font = "600 17px 'Geist Mono', monospace";
    ctx.fillText(`● ${seed.id}`, 28, 46);

    ctx.fillStyle = fgSub;
    ctx.font = "500 15px 'Geist Mono', monospace";
    ctx.textAlign = "right";
    ctx.fillText(seed.tag, W - 28, 46);
    ctx.textAlign = "left";

    ctx.fillStyle = fgMain;
    ctx.font = "500 23px 'Inter Tight', 'Inter', sans-serif";
    const titleLines = wrapLines(ctx, seed.title, W - 56, 2);
    titleLines.forEach((ln, i) => {
      ctx.fillText(ln, 28, 92 + i * 31);
    });

    drawRoundedRect(ctx, 26, 154, W - 52, 102, 12);
    ctx.fillStyle =
      variant === "heatmap"
        ? "rgba(255, 255, 255, 0.45)"
        : isLightBg
        ? "#FFFFFF"
        : "rgba(0, 0, 0, 0.56)";
    ctx.fill();
    ctx.strokeStyle = isLightBg ? "rgba(0,0,0,0.08)" : "rgba(255,255,255,0.09)";
    ctx.lineWidth = 1.5;
    ctx.stroke();

    seed.code.forEach((line, i) => {
      ctx.font = "500 15.5px 'Geist Mono', monospace";
      if (variant === "dark") {
        ctx.fillStyle = i === 0 ? "#FF8FBF" : i === 1 ? "#FFCF9C" : "#A6EF80";
      } else {
        ctx.fillStyle = "#1D1C1B";
      }
      ctx.fillText(line.slice(0, 38), 42, 184 + i * 26);
    });

    drawRoundedRect(ctx, 26, 270, 212, 30, 8);
    ctx.fillStyle = isLightBg ? "rgba(29,28,27,0.88)" : acc.badgeBg;
    ctx.fill();
    ctx.fillStyle = isLightBg ? "#FFFFFF" : acc.badgeFg;
    ctx.font = "600 14.5px 'Geist Mono', monospace";
    ctx.fillText(seed.score, 38, 290);

    ctx.restore();

    drawRoundedRect(ctx, 2, 2, W - 4, H - 4, 24);
    if (variant === "dark") {
      const rim = ctx.createLinearGradient(0, 0, W, H);
      rim.addColorStop(0, "rgba(255, 143, 191, 0.48)");
      rim.addColorStop(0.5, "rgba(255, 207, 156, 0.22)");
      rim.addColorStop(1, "rgba(166, 239, 128, 0.35)");
      ctx.strokeStyle = rim;
      ctx.lineWidth = 3;
    } else {
      ctx.strokeStyle = "rgba(0, 0, 0, 0.10)";
      ctx.lineWidth = 2;
    }
    ctx.stroke();

    const tex = new THREE.CanvasTexture(canvas);
    tex.colorSpace = THREE.SRGBColorSpace;
    tex.anisotropy = 4;
    tex.needsUpdate = true;
    return tex;
  });
}

export function disposeTexturePool(pool: THREE.CanvasTexture[]): void {
  pool.forEach((tex) => tex.dispose());
}
