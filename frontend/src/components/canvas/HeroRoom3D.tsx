import React, { useEffect, useRef } from "react";
import * as THREE from "three";
import {
  buildQuestionTexturePool,
  disposeTexturePool,
} from "../../lib/questionCardTextures";

interface HeroRoom3DProps {
  /** Normalized 0..1 scroll progress through the Hero + 3-Col Stage */
  progressRef: React.MutableRefObject<number>;
  minimalMotion: boolean;
}

interface WallTileSlot {
  mesh: THREE.Mesh;
  baseOpacity: number;
  phaseOffset: number;
}

/**
 * Zona 01–02 Three.js 3D Perspective Wireframe Room replacing Jockey's MP4 video walls
 * with 24 crisp illuminated Stack Overflow Text & Code Cards (THREE.CanvasTexture):
 * - 0.00..0.30: Inside 3D Wireframe Room (gentle parallax + shimmering text tiles)
 * - 0.30..0.58: Camera pullback into floating 3D Wireframe Cube in pure #000 void
 * - 0.58..0.82: Hinged 5-face Cross-Net Unfold + warm coral particle dissolution
 * - 0.82..1.00: Re-folds into compact Violet Particle Cube for 3-Col "01 · DIAGNOSE"
 *
 * Strictly obeys ui-ux-pro-max Three.js guardrails:
 * - Shared 12-texture VRAM pool (< 8 MB)
 * - Container clientWidth/clientHeight sizing (never window.innerWidth)
 * - IntersectionObserver offscreen pause
 * - Explicit geometry/material/texture/renderer .dispose() on unmount
 */
export const HeroRoom3D: React.FC<HeroRoom3DProps> = ({
  progressRef,
  minimalMotion,
}) => {
  const hostRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const host = hostRef.current;
    if (!host) return;

    const width = Math.max(host.clientWidth, 320);
    const height = Math.max(host.clientHeight, 320);

    const scene = new THREE.Scene();
    scene.background = new THREE.Color(0x000000);

    const camera = new THREE.PerspectiveCamera(56, width / height, 0.1, 80);
    camera.position.set(0, 0, 3.05);

    let renderer: THREE.WebGLRenderer;
    try {
      renderer = new THREE.WebGLRenderer({
        antialias: true,
        powerPreference: "high-performance",
        alpha: false,
      });
    } catch {
      return;
    }

    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.setSize(width, height, false);
    renderer.domElement.style.width = "100%";
    renderer.domElement.style.height = "100%";
    renderer.domElement.style.display = "block";
    host.appendChild(renderer.domElement);

    const textures = buildQuestionTexturePool("dark");
    const disposablesGeo: THREE.BufferGeometry[] = [];
    const disposablesMat: THREE.Material[] = [];

    // Cube room dimensions (6x4 wide cinema room matching Jockey's proportions)
    const RW = 6.4;
    const RH = 4.2;
    const RD = 4.4;

    const rootGroup = new THREE.Group();
    scene.add(rootGroup);

    const gridMat = new THREE.LineBasicMaterial({
      color: 0xffffff,
      transparent: true,
      opacity: 0.11,
    });
    disposablesMat.push(gridMat);

    // Helper: creates a hairline wireframe grid panel centered on local XY
    const makeGridPanel = (w: number, h: number, cols: number, rows: number) => {
      const pts: number[] = [];
      for (let i = 0; i <= cols; i++) {
        const x = -w / 2 + (w * i) / cols;
        pts.push(x, -h / 2, 0, x, h / 2, 0);
      }
      for (let j = 0; j <= rows; j++) {
        const y = -h / 2 + (h * j) / rows;
        pts.push(-w / 2, y, 0, w / 2, y, 0);
      }
      const geo = new THREE.BufferGeometry();
      geo.setAttribute("position", new THREE.Float32BufferAttribute(pts, 3));
      disposablesGeo.push(geo);
      return new THREE.LineSegments(geo, gridMat);
    };

    const tiles: WallTileSlot[] = [];
    const sharedPlaneGeo = new THREE.PlaneGeometry(1, 1);
    disposablesGeo.push(sharedPlaneGeo);

    const populateWall = (
      parent: THREE.Object3D,
      w: number,
      h: number,
      cols: number,
      rows: number,
      activeCells: [number, number][],
      texOffset: number
    ) => {
      parent.add(makeGridPanel(w, h, cols, rows));
      const cellW = w / cols;
      const cellH = h / rows;

      activeCells.forEach(([c, r], idx) => {
        const tex = textures[(texOffset + idx) % textures.length];
        const mat = new THREE.MeshBasicMaterial({
          map: tex,
          transparent: true,
          opacity: 0.92,
          side: THREE.DoubleSide,
        });
        disposablesMat.push(mat);

        const mesh = new THREE.Mesh(sharedPlaneGeo, mat);
        mesh.scale.set(cellW * 0.9, cellH * 0.86, 1);
        const x = -w / 2 + (c + 0.5) * cellW;
        const y = h / 2 - (r + 0.5) * cellH;
        mesh.position.set(x, y, 0.02);
        parent.add(mesh);

        tiles.push({
          mesh,
          baseOpacity: 0.72 + ((idx * 17) % 28) / 100,
          phaseOffset: idx * 0.85,
        });
      });
    };

    // 1. Back Wall (anchored at z = -RD/2)
    const backWall = new THREE.Group();
    backWall.position.set(0, 0, -RD / 2);
    populateWall(
      backWall,
      RW,
      RH,
      6,
      4,
      [
        [0, 0],
        [1, 0],
        [3, 0],
        [0, 1],
        [3, 1],
        [4, 1],
        [5, 1],
        [3, 2],
        [1, 3],
        [2, 3],
        [3, 3],
        [5, 3],
      ],
      0
    );
    rootGroup.add(backWall);

    // 2. Left Hinged Wall (pivots along x = -RW/2 edge of Back Wall!)
    const leftPivot = new THREE.Group();
    leftPivot.position.set(-RW / 2, 0, -RD / 2);
    const leftPanel = new THREE.Group();
    leftPanel.position.set(0, 0, RD / 2);
    leftPanel.rotation.y = Math.PI / 2;
    populateWall(
      leftPanel,
      RD,
      RH,
      4,
      4,
      [
        [0, 0],
        [2, 0],
        [1, 1],
        [3, 1],
        [0, 2],
        [2, 2],
        [1, 3],
        [3, 3],
      ],
      3
    );
    leftPivot.add(leftPanel);
    rootGroup.add(leftPivot);

    // 3. Right Hinged Wall (pivots along x = +RW/2 edge of Back Wall!)
    const rightPivot = new THREE.Group();
    rightPivot.position.set(RW / 2, 0, -RD / 2);
    const rightPanel = new THREE.Group();
    rightPanel.position.set(0, 0, RD / 2);
    rightPanel.rotation.y = -Math.PI / 2;
    populateWall(
      rightPanel,
      RD,
      RH,
      4,
      4,
      [
        [1, 0],
        [3, 0],
        [0, 1],
        [2, 1],
        [1, 2],
        [3, 2],
        [0, 3],
        [2, 3],
      ],
      6
    );
    rightPivot.add(rightPanel);
    rootGroup.add(rightPivot);

    // 4. Top Hinged Wall (Ceiling, pivots along y = +RH/2 edge of Back Wall!)
    const topPivot = new THREE.Group();
    topPivot.position.set(0, RH / 2, -RD / 2);
    const topPanel = new THREE.Group();
    topPanel.position.set(0, 0, RD / 2);
    topPanel.rotation.x = Math.PI / 2;
    populateWall(
      topPanel,
      RW,
      RD,
      6,
      3,
      [
        [1, 0],
        [3, 0],
        [4, 0],
        [0, 1],
        [2, 1],
        [4, 2],
      ],
      2
    );
    topPivot.add(topPanel);
    rootGroup.add(topPivot);

    // 5. Bottom Hinged Wall (Floor, pivots along y = -RH/2 edge of Back Wall!)
    const botPivot = new THREE.Group();
    botPivot.position.set(0, -RH / 2, -RD / 2);
    const botPanel = new THREE.Group();
    botPanel.position.set(0, 0, RD / 2);
    botPanel.rotation.x = -Math.PI / 2;
    populateWall(
      botPanel,
      RW,
      RD,
      6,
      3,
      [
        [0, 0],
        [2, 1],
        [4, 0],
        [1, 2],
        [3, 2],
        [5, 1],
      ],
      5
    );
    botPivot.add(botPanel);
    rootGroup.add(botPivot);

    // 6. Coral -> Violet Point-Cloud Shimmer Particles (Jockey Phase C & 3-Col Stage!)
    const particleCount = 1200;
    const pPositions = new Float32Array(particleCount * 3);
    for (let i = 0; i < particleCount; i++) {
      const face = i % 5;
      const u = (Math.random() - 0.5) * RW;
      const v = (Math.random() - 0.5) * RH;
      if (face === 0) {
        pPositions[i * 3] = u;
        pPositions[i * 3 + 1] = v;
        pPositions[i * 3 + 2] = -RD / 2 + 0.05;
      } else if (face === 1) {
        pPositions[i * 3] = -RW / 2 - Math.random() * 3.2;
        pPositions[i * 3 + 1] = v;
        pPositions[i * 3 + 2] = -RD / 2 + 0.05;
      } else if (face === 2) {
        pPositions[i * 3] = RW / 2 + Math.random() * 3.2;
        pPositions[i * 3 + 1] = v;
        pPositions[i * 3 + 2] = -RD / 2 + 0.05;
      } else if (face === 3) {
        pPositions[i * 3] = u;
        pPositions[i * 3 + 1] = RH / 2 + Math.random() * 2.4;
        pPositions[i * 3 + 2] = -RD / 2 + 0.05;
      } else {
        pPositions[i * 3] = u;
        pPositions[i * 3 + 1] = -RH / 2 - Math.random() * 2.4;
        pPositions[i * 3 + 2] = -RD / 2 + 0.05;
      }
    }
    const pGeo = new THREE.BufferGeometry();
    pGeo.setAttribute("position", new THREE.BufferAttribute(pPositions, 3));
    disposablesGeo.push(pGeo);

    const pMat = new THREE.PointsMaterial({
      color: 0xff8c5a,
      size: 0.065,
      transparent: true,
      opacity: 0,
      blending: THREE.AdditiveBlending,
      depthWrite: false,
    });
    disposablesMat.push(pMat);
    const particles = new THREE.Points(pGeo, pMat);
    rootGroup.add(particles);

    // Subtle pointer parallax
    const pointer = { x: 0, y: 0, tx: 0, ty: 0 };
    const onPointerMove = (e: PointerEvent) => {
      const rect = host.getBoundingClientRect();
      if (!rect.width || !rect.height) return;
      pointer.tx = ((e.clientX - rect.left) / rect.width - 0.5) * 2;
      pointer.ty = ((e.clientY - rect.top) / rect.height - 0.5) * 2;
    };
    window.addEventListener("pointermove", onPointerMove, { passive: true });

    // Container-based ResizeObserver ONLY for the canvas element itself (never document.body!)
    const handleResize = () => {
      const w = Math.max(host.clientWidth, 280);
      const h = Math.max(host.clientHeight, 260);
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
      renderer.setSize(w, h, false);
    };
    window.addEventListener("resize", handleResize, { passive: true });

    // Pause WebGL render loop automatically when scrolled completely offscreen!
    let isVisible = true;
    const io = new IntersectionObserver(
      (entries) => {
        isVisible = entries[0]?.isIntersecting ?? true;
      },
      { threshold: 0.01 }
    );
    io.observe(host);

    const coralColor = new THREE.Color(0xff8c5a);
    const violetColor = new THREE.Color(0xc084fc);
    const smooth = { p: 0 };
    let rafId = 0;

    const animate = (nowMs: number) => {
      rafId = requestAnimationFrame(animate);
      if (!isVisible) return;

      const t = nowMs * 0.001;
      const targetP = Math.max(0, Math.min(1, progressRef.current));
      smooth.p += (targetP - smooth.p) * (minimalMotion ? 0.35 : 0.09);
      const p = smooth.p;

      pointer.x += (pointer.tx - pointer.x) * 0.06;
      pointer.y += (pointer.ty - pointer.y) * 0.06;

      // Phase A->B: Camera Pullback (0..0.55)
      const pullback = Math.min(1, p / 0.55);
      const easedPull = 1 - Math.pow(1 - pullback, 3);

      // Phase C: Unfold Net (0.50..0.76) -> Re-fold (0.78..0.95)
      let unfold = 0;
      if (p > 0.5 && p <= 0.78) {
        unfold = Math.min(1, (p - 0.5) / 0.2);
      } else if (p > 0.78) {
        unfold = Math.max(0, 1 - (p - 0.78) / 0.16);
      }
      const unfoldAngle = unfold * (Math.PI / 2);

      // Apply hinged origami unfold rotations
      leftPivot.rotation.y = -unfoldAngle;
      rightPivot.rotation.y = unfoldAngle;
      topPivot.rotation.x = unfoldAngle;
      botPivot.rotation.x = -unfoldAngle;

      // Camera pullback Z + subtle framing offset
      const isNarrow = host.clientWidth < 640;
      const baseZ = isNarrow ? 5.2 : 2.95;
      const pullZ = isNarrow ? 13.5 : 10.6;
      const finalCubeZ = isNarrow ? 12.8 : 11.4;
      const zPos =
        p < 0.75
          ? baseZ + easedPull * (pullZ - baseZ) + unfold * 2.2
          : pullZ + 2.2 - ((p - 0.75) / 0.25) * (pullZ + 2.2 - finalCubeZ);

      camera.position.x = minimalMotion ? 0 : pointer.x * 0.28 * (1 - unfold * 0.6);
      camera.position.y =
        (minimalMotion ? 0 : -pointer.y * 0.18 * (1 - unfold * 0.6)) +
        (p > 0.35 ? 0.28 : 0);
      camera.position.z = zPos;
      camera.lookAt(0, p > 0.35 ? -0.1 : 0, -RD * 0.35);

      // Slight sculptural rotation when re-folded for 3-Col "01 · DIAGNOSE"
      const stage3Blend = Math.max(0, Math.min(1, (p - 0.76) / 0.18));
      rootGroup.rotation.y =
        stage3Blend * (0.28 + (minimalMotion ? 0 : Math.sin(t * 0.45) * 0.08));
      rootGroup.rotation.x = stage3Blend * 0.1;

      // Tile visibility & soft breathing shimmer
      const tileFade = 1 - unfold * 0.65 - stage3Blend * 0.45;
      for (let i = 0; i < tiles.length; i++) {
        const slot = tiles[i];
        const pulse = minimalMotion ? 1 : 0.86 + 0.14 * Math.sin(t * 1.15 + slot.phaseOffset);
        (slot.mesh.material as THREE.MeshBasicMaterial).opacity = Math.max(
          0.08,
          slot.baseOpacity * pulse * Math.max(0.22, tileFade)
        );
      }

      // Coral -> Violet Particle Shimmer during Unfold & Stage 3
      const particleVis = Math.max(unfold * 0.85, stage3Blend * 0.78);
      pMat.opacity = particleVis;
      pMat.color.lerpColors(coralColor, violetColor, stage3Blend);
      gridMat.opacity = 0.11 + unfold * 0.06;

      renderer.render(scene, camera);
    };

    rafId = requestAnimationFrame(animate);

    return () => {
      cancelAnimationFrame(rafId);
      io.disconnect();
      window.removeEventListener("pointermove", onPointerMove);
      window.removeEventListener("resize", handleResize);
      disposablesGeo.forEach((g) => g.dispose());
      disposablesMat.forEach((m) => m.dispose());
      disposeTexturePool(textures);
      renderer.dispose();
      if (renderer.domElement.parentNode === host) {
        host.removeChild(renderer.domElement);
      }
    };
  }, [progressRef, minimalMotion]);

  return (
    <div
      ref={hostRef}
      className="w-full h-full bg-black"
      aria-label="Ruang 3D wireframe interaktif berisi kartu teks pertanyaan Stack Overflow"
    />
  );
};
