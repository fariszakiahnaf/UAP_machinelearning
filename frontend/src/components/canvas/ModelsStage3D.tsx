import React, { useEffect, useRef } from "react";
import * as THREE from "three";
import { buildQuestionTexturePool, disposeTexturePool } from "../../lib/questionCardTextures";

interface ModelsStage3DProps {
  actIndex: 0 | 1 | 2;
  minimalMotion: boolean;
}

/**
 * Zona 05 — Exact Jockey Light 3D Models Stage (Pure #FFFFFF Canvas):
 * - Act 0 (BI-LSTM + ATTENTION): 6-face Cross-Net unfolded text cards (clean light surfaces)
 * - Act 1 (DISTILBERT FINE-TUNED): 3x4 tilted 3D floor grid switching to signature Tri-Color Heatmap (#A6EF80/#FFCF9C/#FF8FBF)
 * - Act 2 (LIME + MCVE): Gentle angled perspective stream of light text cards
 *
 * Strictly follows ui-ux-pro-max Three.js guardrails:
 * - Shared 12-texture CanvasTexture pool (<8MB VRAM)
 * - Container clientWidth/clientHeight sizing (never window.innerWidth)
 * - IntersectionObserver pauses WebGL rAF offscreen
 * - Explicit .dispose() of all geometries, materials, textures & renderer on unmount
 */
export const ModelsStage3D: React.FC<ModelsStage3DProps> = ({ actIndex, minimalMotion }) => {
  const mountRef = useRef<HTMLDivElement>(null);
  const actRef = useRef<0 | 1 | 2>(actIndex);
  actRef.current = actIndex;

  useEffect(() => {
    const container = mountRef.current;
    if (!container) return;

    const width = Math.max(1, container.clientWidth);
    const height = Math.max(1, container.clientHeight);

    const scene = new THREE.Scene();
    scene.background = new THREE.Color(0xffffff);

    const camera = new THREE.PerspectiveCamera(44, width / height, 0.1, 80);
    camera.position.set(0, 1.4, 8.6);
    camera.lookAt(0, 0, 0);

    const renderer = new THREE.WebGLRenderer({
      antialias: true,
      alpha: false,
      powerPreference: "high-performance",
    });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.setSize(width, height, false);
    renderer.domElement.style.width = "100%";
    renderer.domElement.style.height = "100%";
    renderer.domElement.style.display = "block";
    container.appendChild(renderer.domElement);

    const lightPool = buildQuestionTexturePool("light");
    const heatmapPool = buildQuestionTexturePool("heatmap");

    const tileGeo = new THREE.PlaneGeometry(1.75, 1.1);
    const wireGeo = new THREE.EdgesGeometry(tileGeo);
    const wireMat = new THREE.LineBasicMaterial({
      color: 0x1d1c1b,
      transparent: true,
      opacity: 0.14,
    });

    const stageGroup = new THREE.Group();
    scene.add(stageGroup);

    // 12 text-card tiles that smoothly interpolate between Cross-Net (Act 0),
    // Thermal Heatmap Tilted Floor (Act 1), and Receding Stream (Act 2)!
    interface StageTile {
      mesh: THREE.Mesh;
      mat: THREE.MeshBasicMaterial;
      index: number;
      targetPos: THREE.Vector3;
      targetRot: THREE.Euler;
      targetScale: number;
    }

    const tiles: StageTile[] = [];
    for (let i = 0; i < 12; i++) {
      const mat = new THREE.MeshBasicMaterial({
        map: lightPool[i % lightPool.length],
        side: THREE.DoubleSide,
        transparent: true,
        opacity: 1,
      });
      const mesh = new THREE.Mesh(tileGeo, mat);
      const border = new THREE.LineSegments(wireGeo, wireMat);
      mesh.add(border);
      stageGroup.add(mesh);

      tiles.push({
        mesh,
        mat,
        index: i,
        targetPos: new THREE.Vector3(),
        targetRot: new THREE.Euler(),
        targetScale: 1,
      });
    }

    // Cross-net coordinates for first 6 tiles (Bi-LSTM unfolded cube net), outer 6 form subtle halo ring
    const crossCoords: [number, number, number][] = [
      [0, 0, 0],
      [-1.95, 0, 0],
      [1.95, 0, 0],
      [0, 1.25, 0],
      [0, -1.25, 0],
      [3.9, 0, 0],
    ];

    let visible = true;
    const io = new IntersectionObserver(
      (entries) => {
        visible = entries[0]?.isIntersecting ?? true;
      },
      { threshold: 0.05 }
    );
    io.observe(container);

    const onResize = () => {
      if (!container) return;
      const w = Math.max(1, container.clientWidth);
      const h = Math.max(1, container.clientHeight);
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
      renderer.setSize(w, h, false);
    };
    window.addEventListener("resize", onResize, { passive: true });

    let pointerX = 0;
    let pointerY = 0;
    const onPointerMove = (e: PointerEvent) => {
      const rect = container.getBoundingClientRect();
      if (rect.width <= 0 || rect.height <= 0) return;
      pointerX = ((e.clientX - rect.left) / rect.width - 0.5) * 2;
      pointerY = ((e.clientY - rect.top) / rect.height - 0.5) * 2;
    };
    container.addEventListener("pointermove", onPointerMove, { passive: true });

    let lastTextureAct = -1;
    let rafId = 0;
    const clock = new THREE.Clock();

    const animate = () => {
      rafId = requestAnimationFrame(animate);
      if (!visible) return;

      const t = minimalMotion ? 0 : clock.getElapsedTime();
      const act = actRef.current;

      // Switch texture pool cleanly only when entering/leaving Act 1 (DistilBERT Heatmap!)
      const wantsHeatmap = act === 1 ? 1 : 0;
      if (wantsHeatmap !== lastTextureAct) {
        lastTextureAct = wantsHeatmap;
        const pool = wantsHeatmap ? heatmapPool : lightPool;
        tiles.forEach((tile) => {
          tile.mat.map = pool[tile.index % pool.length];
          tile.mat.needsUpdate = true;
        });
      }

      // Compute smooth target pose per Act
      tiles.forEach((tile, i) => {
        if (act === 0) {
          // ACT 0: BI-LSTM + ATTENTION Cross-Net
          if (i < 6) {
            const [cx, cy, cz] = crossCoords[i];
            tile.targetPos.set(cx - 0.85, cy, cz + Math.sin(t * 0.9 + i) * 0.08);
            tile.targetRot.set(0.12, -0.18 + Math.sin(t * 0.5) * 0.06, 0);
            tile.targetScale = 1.02;
            tile.mat.opacity += (1 - tile.mat.opacity) * 0.1;
          } else {
            const k = i - 6;
            const angle = (k / 6) * Math.PI * 2 + t * 0.12;
            tile.targetPos.set(Math.cos(angle) * 5.2, Math.sin(angle) * 2.4, -2.5);
            tile.targetRot.set(0.1, 0, 0);
            tile.targetScale = 0.62;
            tile.mat.opacity += (0.28 - tile.mat.opacity) * 0.1;
          }
        } else if (act === 1) {
          // ACT 1: DISTILBERT FINE-TUNED Tilted 3x4 Tri-Color Heatmap Floor (Exact Jockey Pegasus!)
          const col = i % 4;
          const row = Math.floor(i / 4);
          const x = (col - 1.5) * 2.02;
          const z = (row - 1) * 1.45;
          const wave = Math.sin(t * 1.1 + col * 0.7 + row * 0.5) * 0.12;
          tile.targetPos.set(x, -0.55 + wave, z);
          tile.targetRot.set(-Math.PI / 2.65, 0, 0.12);
          tile.targetScale = 1.04;
          tile.mat.opacity += (1 - tile.mat.opacity) * 0.12;
        } else {
          // ACT 2: LIME + MCVE Receding Perspective Ribbon
          const col = i % 4;
          const row = Math.floor(i / 4);
          const x = (col - 1.5) * 2.15;
          const y = (1 - row) * 1.38 + Math.sin(t * 0.8 + col) * 0.06;
          const z = -row * 1.4;
          tile.targetPos.set(x, y, z);
          tile.targetRot.set(-0.22, (col - 1.5) * -0.14, 0);
          tile.targetScale = 0.94;
          tile.mat.opacity += (0.94 - tile.mat.opacity) * 0.1;
        }

        const lerpK = minimalMotion ? 0.25 : 0.085;
        tile.mesh.position.lerp(tile.targetPos, lerpK);
        tile.mesh.rotation.x += (tile.targetRot.x - tile.mesh.rotation.x) * lerpK;
        tile.mesh.rotation.y += (tile.targetRot.y - tile.mesh.rotation.y) * lerpK;
        tile.mesh.rotation.z += (tile.targetRot.z - tile.mesh.rotation.z) * lerpK;
        const s = tile.mesh.scale.x + (tile.targetScale - tile.mesh.scale.x) * lerpK;
        tile.mesh.scale.setScalar(s);
      });

      // Gentle damped mouse parallax on camera
      const targetCamX = pointerX * 0.55;
      const targetCamY = (act === 1 ? 2.15 : 0.75) - pointerY * 0.35;
      const targetCamZ = act === 1 ? 8.3 : 8.7;
      camera.position.x += (targetCamX - camera.position.x) * 0.06;
      camera.position.y += (targetCamY - camera.position.y) * 0.06;
      camera.position.z += (targetCamZ - camera.position.z) * 0.06;
      camera.lookAt(0, act === 1 ? -0.35 : 0, 0);

      renderer.render(scene, camera);
    };

    animate();

    return () => {
      cancelAnimationFrame(rafId);
      io.disconnect();
      window.removeEventListener("resize", onResize);
      container.removeEventListener("pointermove", onPointerMove);
      tiles.forEach((t) => t.mat.dispose());
      tileGeo.dispose();
      wireGeo.dispose();
      wireMat.dispose();
      disposeTexturePool(lightPool);
      disposeTexturePool(heatmapPool);
      renderer.dispose();
      if (renderer.domElement.parentNode === container) {
        container.removeChild(renderer.domElement);
      }
    };
  }, [minimalMotion]);

  return <div ref={mountRef} className="w-full h-full" aria-hidden="true" />;
};
