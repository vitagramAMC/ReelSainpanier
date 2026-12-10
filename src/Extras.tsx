import React from "react";
import { AbsoluteFill, Img, OffthreadVideo, staticFile, interpolate, spring } from "remotion";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// ---------------------------------------------------------------------------
// Mascot: « Mie », a little round brioche with big eyes and a magnifying glass.
// talk: 0..1 mouth opening; mood drives eyes/eyebrows.
// ---------------------------------------------------------------------------
export type Mood = "neutral" | "shock" | "happy" | "think";

export const Mascot: React.FC<{ frame: number; fps: number; talk: number; mood: Mood; size?: number; moodStart?: number }> = ({ frame, fps, talk, mood, size = 250, moodStart = 0 }) => {
  const t = frame / fps;
  const ml = frame - moodStart;
  const react = spring({ frame: ml, fps, config: { stiffness: 380, damping: 9 } });
  const bob = Math.sin(t * 3.1) * 5 + (mood === "happy" ? Math.abs(Math.sin(t * 7)) * -10 : 0);
  const squash = 1 + Math.sin(t * 6.2) * 0.015 + talk * 0.03;
  const tilt = mood === "think" ? -8 + Math.sin(t * 2) * 2 : mood === "shock" ? interpolate(react, [0, 1], [0, -4]) : Math.sin(t * 1.7) * 2;
  // blink every ~3.3 s
  const bt = (frame % Math.round(fps * 3.3));
  const blink = bt < 3 ? 0.12 : 1;
  const eyeOpen = mood === "happy" ? 0 : blink * (mood === "shock" ? interpolate(react, [0, 1], [1, 1.25]) : 1);
  const pupil = mood === "shock" ? 7 : 11;
  const look = mood === "think" ? -4 : Math.sin(t * 0.9) * 3;
  const mouthH = mood === "shock" ? Math.max(14, 6 + talk * 26) : 4 + talk * 24;
  const mouthW = mood === "shock" ? 22 : 30 + talk * 6;
  const lensBob = Math.sin(t * 2.4 + 1) * 6;
  const sweat = mood === "shock" ? interpolate(ml % Math.round(fps * 1.4), [0, fps * 1.4], [0, 40]) : -1;
  return (
    <svg width={size} height={size} viewBox="0 0 260 260" style={{ overflow: "visible" }}>
      <defs>
        <radialGradient id="bun" cx="40%" cy="30%" r="80%">
          <stop offset="0" stopColor="#FFD58A" />
          <stop offset="0.55" stopColor="#F2B04F" />
          <stop offset="1" stopColor="#C97C22" />
        </radialGradient>
        <radialGradient id="lens" cx="35%" cy="35%" r="70%">
          <stop offset="0" stopColor="#ffffff" stopOpacity="0.85" />
          <stop offset="1" stopColor="#bfe6ff" stopOpacity="0.35" />
        </radialGradient>
      </defs>
      <g transform={`translate(0 ${bob}) rotate(${tilt} 130 170)`}>
        {/* shadow */}
        <ellipse cx="130" cy="250" rx={70 - bob} ry="9" fill="rgba(16,24,40,.22)" />
        {/* feet */}
        <ellipse cx="102" cy="238" rx="20" ry="11" fill="#B36A1C" />
        <ellipse cx="158" cy="238" rx="20" ry="11" fill="#B36A1C" />
        {/* body */}
        <g transform={`translate(130 160) scale(${1 / squash} ${squash}) translate(-130 -160)`}>
          <ellipse cx="130" cy="150" rx="96" ry="86" fill="url(#bun)" stroke="#A9661C" strokeWidth="4" />
          {/* brioche top lobes */}
          <path d="M70 92 Q85 60 112 70 Q130 48 150 70 Q178 60 192 92" fill="none" stroke="#FFE3B0" strokeWidth="7" strokeLinecap="round" opacity="0.8" />
          {/* sugar sprinkles */}
          {[[92, 78], [120, 62], [146, 66], [170, 82], [104, 98], [160, 100]].map(([x, y], i) => (
            <rect key={i} x={x} y={y} width="6" height="3" rx="1.5" fill="#fff" opacity="0.9" transform={`rotate(${i * 37} ${x} ${y})`} />
          ))}
          {/* cheeks */}
          <ellipse cx="80" cy="168" rx="16" ry="10" fill="#FF8A8A" opacity="0.55" />
          <ellipse cx="180" cy="168" rx="16" ry="10" fill="#FF8A8A" opacity="0.55" />
          {/* eyes */}
          {[96, 164].map((x, i) => (
            <g key={i}>
              {mood === "happy" ? (
                <path d={`M${x - 16} 142 Q${x} 124 ${x + 16} 142`} fill="none" stroke="#2a1a0c" strokeWidth="6" strokeLinecap="round" />
              ) : (
                <g transform={`translate(${x} 138) scale(1 ${eyeOpen}) translate(${-x} -138)`}>
                  <ellipse cx={x} cy="138" rx="21" ry="25" fill="#fff" stroke="#2a1a0c" strokeWidth="3" />
                  <circle cx={x + look} cy="142" r={pupil} fill="#2a1a0c" />
                  <circle cx={x + look + 4} cy="136" r="4" fill="#fff" />
                </g>
              )}
              {/* eyebrows */}
              <path
                d={mood === "shock" ? `M${x - 18} ${100 - react * 8} Q${x} ${92 - react * 10} ${x + 18} ${100 - react * 8}` : mood === "think" ? `M${x - 16} ${i ? 104 : 108} L${x + 16} ${i ? 98 : 104}` : `M${x - 16} 106 Q${x} 100 ${x + 16} 106`}
                fill="none" stroke="#7a4512" strokeWidth="5" strokeLinecap="round" />
            </g>
          ))}
          {/* mouth */}
          <g transform="translate(130 192)">
            {mood === "happy" && talk < 0.15 ? (
              <path d="M-22 -4 Q0 18 22 -4" fill="#7a1f1f" stroke="#2a1a0c" strokeWidth="3" />
            ) : (
              <>
                <ellipse cx="0" cy="0" rx={mouthW / 2} ry={mouthH / 2} fill="#7a1f1f" stroke="#2a1a0c" strokeWidth="3" />
                {mouthH > 14 && <ellipse cx="0" cy={mouthH / 4} rx={mouthW / 3.2} ry={mouthH / 6} fill="#ff7a8a" />}
              </>
            )}
          </g>
          {/* sweat drop when shocked */}
          {sweat >= 0 && <path d={`M206 ${96 + sweat} q8 12 0 18 q-8 -6 0 -18`} fill="#7cc8ff" opacity={interpolate(sweat, [0, 40], [1, 0])} />}
        </g>
        {/* arm + magnifying glass */}
        <g transform={`translate(0 ${lensBob})`}>
          <path d="M214 170 Q236 150 232 120" fill="none" stroke="#B36A1C" strokeWidth="9" strokeLinecap="round" />
          <line x1="232" y1="118" x2="240" y2="88" stroke="#3b2b1b" strokeWidth="10" strokeLinecap="round" />
          <circle cx="246" cy="62" r="30" fill="url(#lens)" stroke="#3b2b1b" strokeWidth="8" />
          <path d="M232 52 Q238 42 250 40" stroke="#fff" strokeWidth="4" strokeLinecap="round" fill="none" />
        </g>
        <path d="M46 172 Q26 186 32 204" fill="none" stroke="#B36A1C" strokeWidth="9" strokeLinecap="round" />
      </g>
    </svg>
  );
};

// ---------------------------------------------------------------------------
// Supermarket aisle for the hook: shelves full of generic boxes, product blurred
// in the centre, slow push-in, blur lifts at revealAt (seconds, local).
// ---------------------------------------------------------------------------
const BOX_COL = ["#e63946", "#f4a261", "#2a9d8f", "#457b9d", "#e9c46a", "#8d5fd3", "#ff6fb5", "#3a86ff", "#fb8500", "#06d6a0"];
const rnd = (i: number) => { const x = Math.sin(i * 12.9898) * 43758.5453; return x - Math.floor(x); };

export const Aisle: React.FC<{ lf: number; fps: number; photo?: string; revealAt: number; title: string; pill?: string }> = ({ lf, fps, photo, revealAt, title, pill }) => {
  const t = lf / fps;
  const zoom = interpolate(t, [0, 10], [1.0, 1.2], { ...clamp });
  const blur = interpolate(t, [revealAt - 0.05, revealAt + 0.35], [26, 0], clamp);
  const flash = interpolate(t, [revealAt, revealAt + 0.25], [0.5, 0], clamp);
  const titleK = spring({ frame: lf, fps, config: { stiffness: 260, damping: 13 } });
  const pillK = spring({ frame: lf - Math.round(revealAt * fps), fps, config: { stiffness: 300, damping: 12 } });
  const shelvesY = [380, 760, 1140, 1520];
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: `scale(${zoom})`, transformOrigin: "50% 52%" }}>
        {/* back wall + lights */}
        <AbsoluteFill style={{ background: "linear-gradient(180deg,#f4f1ea 0%,#e8e2d6 55%,#cfc6b6 100%)" }} />
        <svg width="1080" height="1920" style={{ position: "absolute", inset: 0 }}>
          {[0, 1, 2].map((i) => (
            <rect key={i} x={120 + i * 320} y="40" width="200" height="16" rx="8" fill="#fffbe6" opacity="0.9" />
          ))}
          {shelvesY.map((y, si) => (
            <g key={si}>
              {/* products on shelf (blurred background) */}
              {Array.from({ length: 9 }).map((_, k) => {
                const i = si * 20 + k;
                const w = 90 + rnd(i) * 40, h = 150 + rnd(i + 7) * 130;
                const x = 20 + k * 118;
                const c = BOX_COL[Math.floor(rnd(i + 3) * BOX_COL.length)];
                return (
                  <g key={k}>
                    <rect x={x} y={y - h} width={w} height={h} rx="8" fill={c} />
                    <rect x={x + 10} y={y - h + 20} width={w - 20} height={h * 0.28} rx="5" fill="#fff" opacity="0.75" />
                    <rect x={x} y={y - h} width="10" height={h} fill="#000" opacity="0.12" />
                  </g>
                );
              })}
              <rect x="0" y={y} width="1080" height="34" fill="#b9b2a5" />
              <rect x="0" y={y + 34} width="1080" height="10" fill="#8f877a" />
              {Array.from({ length: 7 }).map((_, k) => (
                <rect key={k} x={40 + k * 150} y={y + 6} width="80" height="22" rx="3" fill="#fff8c4" />
              ))}
            </g>
          ))}
        </svg>
        <AbsoluteFill style={{ filter: "blur(5px)", background: "rgba(255,255,255,0.0)" }} />
        {/* product on the middle shelf */}
        {photo && (
          <div style={{ position: "absolute", left: 0, right: 0, top: 560, display: "flex", justifyContent: "center" }}>
            <div style={{ filter: `blur(${blur}px)`, transform: `scale(${interpolate(blur, [0, 26], [1, 1.04])})` }}>
              <Img src={staticFile(photo)} style={{ height: 600, maxWidth: 780, objectFit: "contain", filter: "drop-shadow(0 26px 30px rgba(0,0,0,.35))" }} />
            </div>
          </div>
        )}
      </AbsoluteFill>
      {/* vignette */}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 55%, rgba(0,0,0,0) 45%, rgba(0,0,0,.45) 100%)" }} />
      <AbsoluteFill style={{ background: "#fff", opacity: flash }} />
      {/* hook text on a dark band */}
      <div style={{ position: "absolute", top: 250, left: 70, right: 110, textAlign: "center", transform: `scale(${interpolate(titleK, [0, 1], [0.85, 1])})`, opacity: titleK }}>
        <div style={{ display: "inline-block", background: "rgba(16,24,40,.9)", borderRadius: 26, padding: "18px 30px" }}>
          <div style={{ fontFamily: "SymFix, Anton, sans-serif", fontSize: title.length > 40 ? 70 : title.length > 24 ? 86 : 110, lineHeight: 1.02, color: "#fff" }}>{title}</div>
        </div>
      </div>
      {pill && t >= revealAt && (
        <div style={{ position: "absolute", top: 1180, left: 0, right: 0, textAlign: "center", opacity: pillK, transform: `scale(${interpolate(pillK, [0, 1], [1.6, 1])}) rotate(-3deg)` }}>
          <span style={{ background: "#E63946", color: "#fff", fontFamily: "'Archivo Black', sans-serif", fontSize: 50, padding: "10px 26px", borderRadius: 16 }}>{pill}</span>
        </div>
      )}
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------------------
// Sticker icons (ingredients, diseases) — flat, outlined, SainPanier style.
// ---------------------------------------------------------------------------
const S = { stroke: "#101828", strokeWidth: 6, strokeLinejoin: "round" as const, strokeLinecap: "round" as const };
export const ICONS: Record<string, { label: string; draw: React.ReactNode }> = {
  sucre: { label: "SUCRE", draw: (<g><polygon points="60,18 104,40 60,62 16,40" fill="#fff" {...S} /><polygon points="16,40 60,62 60,106 16,84" fill="#eef1f0" {...S} /><polygon points="104,40 60,62 60,106 104,84" fill="#d7dcda" {...S} /></g>) },
  palme: { label: "HUILE DE PALME", draw: (<g><path d="M60 16 C40 50 30 66 30 82 a30 30 0 0 0 60 0 C90 66 80 50 60 16Z" fill="#f4a81d" {...S} /><path d="M46 80 a14 14 0 0 0 14 14" fill="none" stroke="#fff" strokeWidth="6" strokeLinecap="round" /></g>) },
  sel: { label: "SEL", draw: (<g><rect x="34" y="40" width="52" height="66" rx="12" fill="#fff" {...S} /><path d="M38 42 Q60 8 82 42Z" fill="#c9d1d9" {...S} /><circle cx="52" cy="30" r="3" fill="#101828" /><circle cx="62" cy="24" r="3" fill="#101828" /><circle cx="70" cy="32" r="3" fill="#101828" /></g>) },
  additif: { label: "ADDITIF", draw: (<g><path d="M46 14 h28 v26 l26 50 a10 10 0 0 1 -9 16 H29 a10 10 0 0 1 -9 -16 l26 -50Z" fill="#c8f7c5" {...S} /><path d="M30 78 h60" {...S} /><text x="60" y="98" textAnchor="middle" fontFamily="Anton" fontSize="28" fill="#101828">E</text></g>) },
  edulcorant: { label: "ÉDULCORANT", draw: (<g><rect x="26" y="24" width="68" height="78" rx="8" fill="#ffd1e8" {...S} /><path d="M26 42 h68" {...S} /><circle cx="60" cy="72" r="14" fill="#fff" {...S} /><path d="M54 72 h12 M60 66 v12" {...S} /></g>) },
  coeur: { label: "CŒUR", draw: (<g><path d="M60 102 C20 74 14 52 22 36 C32 18 54 20 60 38 C66 20 88 18 98 36 C106 52 100 74 60 102Z" fill="#e63946" {...S} /><path d="M24 62 h20 l8 -14 l10 26 l8 -12 h26" fill="none" stroke="#fff" strokeWidth="5" strokeLinecap="round" strokeLinejoin="round" /></g>) },
  dent: { label: "CARIES", draw: (<g><path d="M30 26 C44 14 52 24 60 24 C68 24 76 14 90 26 C100 36 96 56 90 72 C86 86 84 104 76 104 C68 104 68 80 60 80 C52 80 52 104 44 104 C36 104 34 86 30 72 C24 56 20 36 30 26Z" fill="#fff" {...S} /><circle cx="74" cy="44" r="9" fill="#5b3a1a" /></g>) },
  diabete: { label: "DIABÈTE", draw: (<g><rect x="30" y="20" width="60" height="86" rx="12" fill="#e8f1ff" {...S} /><rect x="40" y="32" width="40" height="26" rx="4" fill="#bfe1ff" {...S} /><path d="M60 70 C52 82 50 86 50 90 a10 10 0 0 0 20 0 C70 86 68 82 60 70Z" fill="#e63946" stroke="#101828" strokeWidth="4" /></g>) },
  poids: { label: "SURPOIDS", draw: (<g><rect x="18" y="40" width="84" height="64" rx="14" fill="#fff" {...S} /><path d="M40 62 a20 20 0 0 1 40 0" fill="none" {...S} /><path d="M60 62 L72 50" {...S} /></g>) },
  cancer: { label: "CANCER", draw: (<g><path d="M60 22 C44 22 40 40 48 56 L28 98 L44 104 L60 70 L76 104 L92 98 L72 56 C80 40 76 22 60 22Z" fill="#8d5fd3" {...S} /></g>) },
  nitrite: { label: "NITRITE", draw: (<g><rect x="30" y="30" width="60" height="74" rx="10" fill="#ffe0e0" {...S} /><rect x="40" y="18" width="40" height="14" rx="4" fill="#c9d1d9" {...S} /><text x="60" y="78" textAnchor="middle" fontFamily="Anton" fontSize="26" fill="#101828">E250</text></g>) },
  ble: { label: "BLÉ", draw: (<g><path d="M60 108 V30" {...S} />{[0, 1, 2, 3].map((i) => (<g key={i}><ellipse cx="48" cy={40 + i * 16} rx="12" ry="7" fill="#f2c14e" {...S} transform={`rotate(-30 48 ${40 + i * 16})`} /><ellipse cx="72" cy={40 + i * 16} rx="12" ry="7" fill="#f2c14e" {...S} transform={`rotate(30 72 ${40 + i * 16})`} /></g>))}</g>) },
  oeuf: { label: "ŒUF", draw: (<g><path d="M60 14 C82 14 96 54 96 72 a36 36 0 0 1 -72 0 C24 54 38 14 60 14Z" fill="#fff6e5" {...S} /></g>) },
  cacao: { label: "CACAO", draw: (<g><ellipse cx="60" cy="62" rx="30" ry="44" fill="#7b4a2a" {...S} /><path d="M60 20 V104 M44 30 Q40 62 44 94 M76 30 Q80 62 76 94" fill="none" stroke="#5a341c" strokeWidth="4" /></g>) },
  lait: { label: "LAIT", draw: (<g><path d="M40 30 h40 l10 18 v56 H30 V48Z" fill="#fff" {...S} /><path d="M40 30 l-10 18 M80 30 l10 18" {...S} /><rect x="30" y="64" width="60" height="22" fill="#9fd3ff" stroke="#101828" strokeWidth="4" /></g>) },
  cafe: { label: "CAFÉINE", draw: (<g><path d="M24 44 h60 v30 a26 26 0 0 1 -26 26 h-8 a26 26 0 0 1 -26 -26Z" fill="#fff" {...S} /><path d="M84 52 h8 a12 12 0 0 1 0 24 h-8" fill="none" {...S} /><path d="M44 18 q6 8 0 16 M60 14 q6 8 0 16" fill="none" stroke="#101828" strokeWidth="4" strokeLinecap="round" /></g>) },
  fruit: { label: "FRUIT", draw: (<g><circle cx="60" cy="68" r="36" fill="#ff6b35" {...S} /><path d="M60 32 q2 -14 14 -18" fill="none" {...S} /><ellipse cx="74" cy="20" rx="12" ry="6" fill="#06d6a0" {...S} /></g>) },
  arome: { label: "ARÔME", draw: (<g><rect x="40" y="40" width="40" height="64" rx="8" fill="#e9d5ff" {...S} /><rect x="48" y="22" width="24" height="20" rx="4" fill="#c9d1d9" {...S} /><path d="M24 30 l6 6 M96 30 l-6 6 M20 54 h8 M92 54 h8" stroke="#8d5fd3" strokeWidth="5" strokeLinecap="round" /></g>) },
  eau: { label: "EAU", draw: (<g><path d="M60 14 C40 46 30 62 30 80 a30 30 0 0 0 60 0 C90 62 80 46 60 14Z" fill="#7cc8ff" {...S} /></g>) },
  ultra: { label: "ULTRA-TRANSFORMÉ", draw: (<g><circle cx="60" cy="60" r="36" fill="#fff" {...S} /><path d="M60 24 v-8 M60 104 v-8 M24 60 h-8 M104 60 h-8 M34 34 l-6 -6 M86 86 l6 6 M34 86 l-6 6 M86 34 l6 -6" {...S} /><circle cx="60" cy="60" r="12" fill="#e63946" {...S} /></g>) },
};

export const Sticker: React.FC<{ name: string; lf: number; fps: number; dur: number }> = ({ name, lf, fps, dur }) => {
  const ic = ICONS[name];
  if (!ic) return null;
  const k = spring({ frame: lf, fps, config: { stiffness: 340, damping: 11 } });
  const out = interpolate(lf, [dur - 6, dur], [1, 0], clamp);
  const wob = Math.sin(lf / 5) * 4;
  return (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", opacity: Math.min(k, out), transform: `scale(${interpolate(k, [0, 1], [0.2, 1])}) rotate(${wob}deg)` }}>
      <div style={{ width: 150, height: 150, borderRadius: 34, background: "#fff", boxShadow: "0 10px 24px rgba(16,24,40,.28)", display: "flex", alignItems: "center", justifyContent: "center" }}>
        <svg width="120" height="120" viewBox="0 0 120 120">{ic.draw}</svg>
      </div>
      <div style={{ marginTop: 8, background: "#101828", color: "#fff", fontFamily: "'Archivo Black', sans-serif", fontSize: ic.label.length > 10 ? 20 : 24, padding: "4px 12px", borderRadius: 10, whiteSpace: "nowrap" }}>{ic.label}</div>
    </div>
  );
};

// ---------------------------------------------------------------------------
// Real aisle hook: real store footage, pixelated until revealAt, then the aisle
// goes soft and the real product photo pops in front with a handheld motion.
// ---------------------------------------------------------------------------
export const RealAisle: React.FC<{ lf: number; fps: number; clip: string; photo?: string; revealAt: number; title: string; pill?: string }> = ({ lf, fps, clip, photo, revealAt, title, pill }) => {
  const t = lf / fps;
  const revF = Math.round(revealAt * fps);
  const after = lf >= revF;
  const flash = interpolate(t, [revealAt, revealAt + 0.22], [0.7, 0], clamp);
  const boxIn = spring({ frame: lf, fps, config: { stiffness: 260, damping: 14 } });
  const move = spring({ frame: lf - revF, fps, config: { stiffness: 170, damping: 18 } });
  const card = spring({ frame: lf - revF, fps, config: { stiffness: 230, damping: 13 } });
  const shakeX = Math.sin(t * 4.3) * 7 + Math.sin(t * 9.1) * 2;
  const shakeY = Math.sin(t * 3.1 + 1) * 9 + Math.sin(t * 7.7) * 2;
  const rot = Math.sin(t * 2.2) * 1.6;
  const zoom = interpolate(t, [0, 12], [1.0, 1.1], clamp);
  const boxTop = interpolate(move, [0, 1], [760, 250]);
  const fs = title.length > 40 ? 64 : title.length > 26 ? 76 : 92;
  return (
    <AbsoluteFill style={{ overflow: "hidden", background: "#000" }}>
      <AbsoluteFill style={{ transform: `scale(${zoom})` }}>
        <OffthreadVideo muted playbackRate={0.8} src={staticFile(after ? clip : clip.replace("/r", "/p"))} style={{ width: 1080, height: 1920, objectFit: "cover", filter: after ? "blur(7px) brightness(0.85)" : "none" }} />
      </AbsoluteFill>
      {after && photo && (
        <div style={{ position: "absolute", left: 0, right: 0, top: 560, display: "flex", justifyContent: "center" }}>
          <div style={{ transform: `translate(${shakeX}px, ${shakeY}px) rotate(${rot}deg) scale(${interpolate(card, [0, 1], [0.6, 1])})`, opacity: Math.min(1, card * 1.5), background: "#fff", borderRadius: 34, padding: 26, boxShadow: "0 30px 60px rgba(0,0,0,.45)" }}>
            <Img src={staticFile(photo)} style={{ display: "block", height: 620, maxWidth: 760, objectFit: "contain" }} />
          </div>
        </div>
      )}
      <AbsoluteFill style={{ background: "#fff", opacity: flash }} />
      <div style={{ position: "absolute", top: boxTop, left: 60, right: 60, display: "flex", justifyContent: "center", transform: `scale(${interpolate(boxIn, [0, 1], [0.7, 1])})` }}>
        <div style={{ background: "#E8141B", borderRadius: 28, padding: "20px 34px", boxShadow: "0 8px 24px rgba(0,0,0,.35)", textAlign: "center" }}>
          <div style={{ fontFamily: "'Archivo Black', SymFix, sans-serif", fontSize: fs, lineHeight: 1.08, color: "#fff", textTransform: "uppercase" }}>{title}</div>
        </div>
      </div>
      {pill && after && (
        <div style={{ position: "absolute", top: 1240, left: 0, right: 0, textAlign: "center", opacity: card }}>
          <span style={{ background: "#101828", color: "#fff", fontFamily: "'Archivo Black', sans-serif", fontSize: 44, padding: "10px 24px", borderRadius: 14 }}>{pill}</span>
        </div>
      )}
    </AbsoluteFill>
  );
};
