import React, { useCallback, useEffect, useRef, useState } from "react";
import type {
  ComponentRenderArgs,
  LimeSample,
  PresetQuestion,
} from "./types/eduask";
import {
  sendStreamlitAction,
  subscribeStreamlitRender,
} from "./lib/streamlitBridge";
import { scrollToSection, useSmoothScroll } from "./hooks/useSmoothScroll";
import { usePolarityNav } from "./hooks/usePolarityNav";
import { PolarityNavbar } from "./components/sections/PolarityNavbar";
import { HeroSection } from "./components/sections/HeroSection";
import { UseCasesSection } from "./components/sections/UseCasesSection";
import { IntegrationSection } from "./components/sections/IntegrationSection";
import { ModelsSection } from "./components/sections/ModelsSection";
import { FindingsSection } from "./components/sections/FindingsSection";
import { BenchmarkCardsSection } from "./components/sections/BenchmarkCardsSection";
import { ExplorerBannerSection } from "./components/sections/ExplorerBannerSection";
import { FaqSection } from "./components/sections/FaqSection";
import { FooterSection } from "./components/sections/FooterSection";
import {
  AnalyticsExplorerModal,
  type ExplorerTabKey,
} from "./components/modals/AnalyticsExplorerModal";
import { EngineSettingsModal } from "./components/modals/EngineSettingsModal";
import { StarburstGlyph } from "./components/primitives/JockeyLogo";

function makeReqId(prefix: string): string {
  return `${prefix}-${Date.now()}-${Math.random().toString(36).slice(2, 7)}`;
}

/**
 * EduAsk Root Application — 100% Faithful Jockey Polarity Architecture (#000 <-> #FFF)
 * wired bidirectionally to Streamlit (`app.py`) for live PyTorch Bi-LSTM / DistilBERT,
 * async LIME XAI, 6-criteria MCVE coaching, Batch CSV, and 60k/15k UAP analytics.
 */
export const App: React.FC = () => {
  const [args, setArgs] = useState<ComponentRenderArgs | null>(null);

  // Live Lab Form State
  const [title, setTitle] = useState("");
  const [tags, setTags] = useState("");
  const [body, setBody] = useState("");
  const [modelMode, setModelMode] = useState<"bilstm" | "distilbert" | "both">("bilstm");

  // Pending request IDs for crisp loading feedback
  const [pendingPredictId, setPendingPredictId] = useState<string | null>(null);
  const [pendingLimeId, setPendingLimeId] = useState<string | null>(null);
  const [pendingBatchId, setPendingBatchId] = useState<string | null>(null);
  const [pendingMountId, setPendingMountId] = useState<string | null>(null);

  // LIME hyperparameters + Auto-Translate + Motion preference
  const [limeNumFeatures, setLimeNumFeatures] = useState<number>(10);
  const [limeNumSamples, setLimeNumSamples] = useState<number>(250);
  const [autoTranslate, setAutoTranslate] = useState<boolean>(true);
  const [minimalMotion, setMinimalMotion] = useState<boolean>(false);

  // Modals
  const [explorerOpen, setExplorerOpen] = useState<boolean>(false);
  const [explorerTab, setExplorerTab] = useState<ExplorerTabKey>("benchmark");
  const [settingsOpen, setSettingsOpen] = useState<boolean>(false);

  const bootSeededRef = useRef(false);

  // Smooth scroll (pauses automatically when any modal is open) & Polarity-Aware Navbar
  useSmoothScroll(minimalMotion, explorerOpen || settingsOpen);
  const { polarity, scrolled } = usePolarityNav();

  // Subscribe to Streamlit bidirectional payload
  useEffect(() => {
    return subscribeStreamlitRender((nextArgs) => {
      setArgs(nextArgs);
    });
  }, []);

  // Seed Live Lab with Preset 03 (LQ_CLOSE demo) once on initial boot & trigger immediate predict
  useEffect(() => {
    if (!args || bootSeededRef.current) return;
    bootSeededRef.current = true;
    const presets = args.staticData.presets;
    const initial = presets[2] || presets[0];
    if (initial) {
      setTitle(initial.title);
      setTags(initial.tags);
      setBody(initial.body);
      const reqId = makeReqId("boot-pred");
      setPendingPredictId(reqId);
      sendStreamlitAction({
        action: "predict_only",
        reqId,
        title: initial.title,
        body: initial.body,
        tags: initial.tags,
        modelMode: "bilstm",
        autoTranslate: true,
      });
    }
  }, [args]);

  // Clear loading states once matching reqId arrives from Streamlit
  useEffect(() => {
    if (!args) return;
    if (pendingPredictId && args.predictResponse?.reqId === pendingPredictId) {
      setPendingPredictId(null);
    }
    if (pendingLimeId && args.limeResponse?.reqId === pendingLimeId) {
      setPendingLimeId(null);
    }
    if (pendingBatchId && args.batchResponse?.reqId === pendingBatchId) {
      setPendingBatchId(null);
    }
    if (pendingMountId && args.mountResponse?.reqId === pendingMountId) {
      setPendingMountId(null);
    }
  }, [args, pendingPredictId, pendingLimeId, pendingBatchId, pendingMountId]);

  const dispatchPredict = useCallback(
    (
      nextTitle: string,
      nextBody: string,
      nextTags: string,
      nextMode: "bilstm" | "distilbert" | "both" = modelMode
    ) => {
      const reqId = makeReqId("pred");
      setPendingPredictId(reqId);
      sendStreamlitAction({
        action: "predict_only",
        reqId,
        title: nextTitle,
        body: nextBody,
        tags: nextTags,
        modelMode: nextMode,
        autoTranslate,
      });
    },
    [modelMode, autoTranslate]
  );

  const handleRunPredict = useCallback(() => {
    dispatchPredict(title, body, tags, modelMode);
  }, [dispatchPredict, title, body, tags, modelMode]);

  const handleRunLime = useCallback(
    (modelKey: "bilstm" | "distilbert", targetLabelId?: number) => {
      const reqId = makeReqId("lime");
      setPendingLimeId(reqId);
      sendStreamlitAction({
        action: "run_lime",
        reqId,
        title,
        body,
        tags,
        modelKey,
        targetLabelId: targetLabelId ?? 2,
        numFeatures: limeNumFeatures,
        numSamples: limeNumSamples,
        autoTranslate,
      });
    },
    [title, body, tags, limeNumFeatures, limeNumSamples, autoTranslate]
  );

  const handleSelectPreset = useCallback(
    (preset: PresetQuestion) => {
      setTitle(preset.title);
      setTags(preset.tags);
      setBody(preset.body);
      dispatchPredict(preset.title, preset.body, preset.tags, modelMode);
    },
    [dispatchPredict, modelMode]
  );

  const handleAutoReviseHq = useCallback(() => {
    if (!args) return;
    const rev = args.staticData.hqRevisionDemo;
    setTitle(rev.title);
    setTags(rev.tags);
    setBody(rev.body);
    dispatchPredict(rev.title, rev.body, rev.tags, modelMode);
  }, [args, dispatchPredict, modelMode]);

  const handleQuickPromptSubmit = useCallback(
    (promptTitle: string) => {
      const matched = args?.staticData.presets.find((p) =>
        p.title.toLowerCase().includes(promptTitle.toLowerCase().slice(0, 18))
      );
      if (matched) {
        setTitle(matched.title);
        setTags(matched.tags);
        setBody(matched.body);
        dispatchPredict(matched.title, matched.body, matched.tags, modelMode);
      } else {
        const nextBody =
          body.trim().length > 15
            ? body
            : `Saya mengalami error saat mengerjakan kasus: ${promptTitle}. Berikut langkah yang sudah saya coba namun masih gagal.`;
        const nextTags = tags.trim() || "python";
        setTitle(promptTitle);
        setTags(nextTags);
        setBody(nextBody);
        dispatchPredict(promptTitle, nextBody, nextTags, modelMode);
      }
      scrollToSection("live-lab");
    },
    [args, body, tags, dispatchPredict, modelMode]
  );

  const handleLoadLimeSampleToLab = useCallback(
    (sample: LimeSample) => {
      setTitle(sample.title);
      setTags(sample.tags);
      setBody(sample.body || sample.combined_text);
      dispatchPredict(sample.title, sample.body || sample.combined_text, sample.tags, modelMode);
    },
    [dispatchPredict, modelMode]
  );

  const handleInspectInLiveLab = useCallback(
    (t: string, b: string, tg: string) => {
      setTitle(t);
      setBody(b);
      setTags(tg);
      dispatchPredict(t, b, tg, modelMode);
      window.setTimeout(() => scrollToSection("live-lab"), 120);
    },
    [dispatchPredict, modelMode]
  );

  const handleRunBatch = useCallback((csvContent: string, modelKey: "bilstm" | "distilbert") => {
    const reqId = makeReqId("batch");
    setPendingBatchId(reqId);
    sendStreamlitAction({
      action: "batch_csv",
      reqId,
      csvContent,
      modelKey,
    });
  }, []);

  const handleMountDistilbert = useCallback((repoOrPath: string) => {
    const reqId = makeReqId("mount");
    setPendingMountId(reqId);
    sendStreamlitAction({
      action: "mount_distilbert",
      reqId,
      repoOrPath,
    });
  }, []);

  const openExplorerTab = useCallback((tab: string) => {
    const validTabs: ExplorerTabKey[] = [
      "benchmark",
      "cloud",
      "audit",
      "sankey",
      "error-batch",
      "figures",
    ];
    setExplorerTab(
      validTabs.includes(tab as ExplorerTabKey) ? (tab as ExplorerTabKey) : "benchmark"
    );
    setExplorerOpen(true);
  }, []);

  // Crisp pure black boot screen matching Jockey's dark entry while Streamlit delivers initial args
  if (!args) {
    return (
      <div className="min-h-[100dvh] bg-black text-white flex flex-col items-center justify-center gap-4 px-6">
        <StarburstGlyph size={38} spinning className="text-[#FFCF9C]" />
        <div className="font-mono-tech text-[11.5px] uppercase tracking-[0.1em] text-white/75">
          EDUASK · MENYIAPKAN MODEL BI-LSTM &amp; 60.000 CONTOH SOAL...
        </div>
      </div>
    );
  }

  const { staticData, engineStatus, predictResponse, limeResponse, batchResponse, mountResponse } =
    args;

  return (
    <div className={minimalMotion ? "motion-minimal" : ""}>
      {/* ZONA 00 — Sticky Polarity-Aware Top Navbar (Dark #000 <-> Light #FFF 500ms) */}
      <PolarityNavbar
        polarity={polarity}
        scrolled={scrolled}
        engineStatus={engineStatus}
        onOpenSettings={() => setSettingsOpen(true)}
        onOpenExplorer={() => openExplorerTab("benchmark")}
      />

      <main>
        {/* ZONA 01 & 02 [DARK #000] — Hero 3D Text-Card Room + Pullback + Coral Unfold + 3-Col Stage */}
        <HeroSection
          results={staticData.results}
          minimalMotion={minimalMotion}
          onQuickPromptSubmit={handleQuickPromptSubmit}
          onOpenExplorer={() => openExplorerTab("figures")}
        />

        {/* ZONA 03 [DARK #000] — Capabilities Intro + Spotlight Trio + LIVE LAB + Anti-Leakage Pipeline */}
        <UseCasesSection
          results={staticData.results}
          eda={staticData.eda}
          presets={staticData.presets}
          predSample1k={staticData.predSample1k}
          engineStatus={engineStatus}
          minimalMotion={minimalMotion}
          title={title}
          tags={tags}
          body={body}
          modelMode={modelMode}
          autoTranslate={autoTranslate}
          onChangeTitle={setTitle}
          onChangeTags={setTags}
          onChangeBody={setBody}
          onChangeModelMode={setModelMode}
          onToggleAutoTranslate={setAutoTranslate}
          onSelectPreset={handleSelectPreset}
          onRunPredict={handleRunPredict}
          onRunLime={handleRunLime}
          onAutoReviseHq={handleAutoReviseHq}
          onInspectWallCard={handleInspectInLiveLab}
          onOpenSettings={() => setSettingsOpen(true)}
          onOpenExplorerTab={openExplorerTab}
          predictResponse={predictResponse}
          limeResponse={limeResponse}
          predictLoading={Boolean(pendingPredictId)}
          limeLoading={Boolean(pendingLimeId)}
        />

        {/* === SHARP POLARITY FLIP: DARK #000000 -> PURE LIGHT #FFFFFF === */}

        {/* ZONA 04 [LIGHT #FFF] — LIME Token Inspector + 7 Ambient Ghost Halo + Dot-Grid Code Card */}
        <IntegrationSection
          eda={staticData.eda}
          limeSamples={staticData.limeSamples}
          onLoadSampleToLab={handleLoadLimeSampleToLab}
          onOpenExplorerTab={openExplorerTab}
        />

        {/* ZONA 05 [LIGHT #FFF] — The Models 3D Stage (Bi-LSTM Cross-Net -> DistilBERT Thermal Heatmap + 4 Stems) */}
        <ModelsSection results={staticData.results} minimalMotion={minimalMotion} />

        {/* ZONA 06 [LIGHT #FFF] — 3-Col Swiss Editorial Research Findings */}
        <FindingsSection results={staticData.results} />

        {/* ZONA 07 [LIGHT #FFF] — 3-Card Benchmark 15k + Sliding CPU Toggle + Tri-Color Pro Border */}
        <BenchmarkCardsSection
          results={staticData.results}
          eda={staticData.eda}
          onOpenExplorerTab={openExplorerTab}
        />

        {/* ZONA 08 [LIGHT #FFF] — Deep Analytics Directory Hub (#FAF9F7) */}
        <ExplorerBannerSection onOpenExplorerTab={openExplorerTab} />

        {/* === SHARP POLARITY FLIP: PURE LIGHT #FFFFFF -> PURE DARK #000000 === */}

        {/* ZONA 09 [DARK #000] — 2-Col Exclusive Single-Open FAQ */}
        <FaqSection />
      </main>

      {/* ZONA 10 [DARK #000] — Neon Neural Tracking Canvas CTA + 4-Col Links Footer */}
      <FooterSection
        minimalMotion={minimalMotion}
        onOpenExplorerTab={openExplorerTab}
        onOpenSettings={() => setSettingsOpen(true)}
      />

      {/* Full-Screen Analytics & 300 DPI Modal (Jockey Watch Demo overlay) */}
      <AnalyticsExplorerModal
        open={explorerOpen}
        activeTab={explorerTab}
        onChangeTab={setExplorerTab}
        onClose={() => setExplorerOpen(false)}
        results={staticData.results}
        eda={staticData.eda}
        bilstmHistory={staticData.bilstmHistory}
        distilbertHistory={staticData.distilbertHistory}
        errorSamples={staticData.errorSamples}
        predSample1k={staticData.predSample1k}
        figures={staticData.figures}
        engineStatus={engineStatus}
        batchResponse={batchResponse}
        batchLoading={Boolean(pendingBatchId)}
        onRunBatch={handleRunBatch}
        onInspectInLiveLab={handleInspectInLiveLab}
      />

      {/* Engine & LIME Hyperparameters Modal */}
      <EngineSettingsModal
        open={settingsOpen}
        onClose={() => setSettingsOpen(false)}
        engineStatus={engineStatus}
        mountResponse={mountResponse}
        mountLoading={Boolean(pendingMountId)}
        onMountDistilbert={handleMountDistilbert}
        limeNumFeatures={limeNumFeatures}
        limeNumSamples={limeNumSamples}
        onChangeLimeFeatures={setLimeNumFeatures}
        onChangeLimeSamples={setLimeNumSamples}
        minimalMotion={minimalMotion}
        onToggleMinimalMotion={setMinimalMotion}
      />
    </div>
  );
};
