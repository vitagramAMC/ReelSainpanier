import React from "react";
import { Mascot, Aisle, RealAisle, Sticker, Mood } from "./Extras";
import { AbsoluteFill, Audio, Sequence, Img, staticFile, interpolate, spring, useCurrentFrame, useVideoConfig, Easing } from "remotion";

// ---------- types ----------
export type Seg =
  | { type: "hook"; t: number; title: string; pill: string; art?: "cake" | "none" }
  | { type: "ing1"; t: number; label?: string; word: string; wordAt?: number; strikes?: { text: string; at: number }[] }
  | { type: "bignum"; t: number; value: number; decimals?: number; unit: string; sub: string; card?: { top: string; bottom: string; at: number } }
  | { type: "quiz"; t: number; question: string; options: { text: string; at: number }[]; ctaAt: number }
  | { type: "cubes"; t: number; pill?: string; title: string; count: number; at: number; note?: string }
  | { type: "chips"; t: number; count: number; label: string; items: { code?: string; name: string }[]; extra?: { text: string; at: number } }
  | { type: "scores"; t: number; ns?: string; novaAt?: number; nova?: number }
  | { type: "nuance"; t: number; title?: string; ok: string; warn: string; okAt: number; warnAt: number }
  | { type: "alt"; t: number; title: string; lines: string[]; stats: { text: string; at: number }[] }
  | { type: "tip"; t: number; label?: string; title: string; items: { text: string; at: number }[]; stamp?: { text: string; at: number } }
  | { type: "statement"; t: number; pill?: string; title: string; sub?: string; subAt?: number; stamp?: { text: string; at: number } }
  | { type: "bars"; t: number; title: string; unit: string; rows: { label: string; value: number; at: number; hot?: boolean }[] }
  | { type: "cta"; t: number };

export type Platform = "instagram" | "tiktok" | "youtube";
export type ReelProps = {
  voice: string; voiceDur: number; gap: number;
  ctaFiles: Record<Platform, { file: string; dur: number; caps: [number, string][] }>;
  platform: Platform;
  segs: Seg[]; caps: [number, string][];
  source: string; showSafe?: boolean;
  photo?: string; altPhoto?: string;
  v2?: boolean; env?: number[]; ctaEnv?: Partial<Record<Platform, number[]>>;
  stickers?: { t: number; icon: string }[]; hookTitle?: string; revealAt?: number; revealPill?: string; aisleClip?: string;
};

export const FPS = 30;
export const reelDuration = (p: ReelProps) => p.voiceDur + p.gap + p.ctaFiles[p.platform].dur + 0.6;

// ---------- style ----------
const C = { bg: "#76C713", ink: "#101828", white: "#ffffff", red: "#E63946", grey: "rgba(16,24,40,.78)", soft: "rgba(16,24,40,.82)", lime: "#9fe05a" };
const TITLE = "SymFix, Anton, 'Archivo Black', sans-serif";
const BOLD = "SymFix, 'Archivo Black', Anton, sans-serif";
const SYM_CSS = "@font-face{font-family:SymFix;src:local('DejaVu Sans Bold'),local('DejaVuSans-Bold'),local('DejaVu Sans');unicode-range:U+2248,U+2260,U+00D7,U+2192,U+2264,U+2265;}";
const BODY = "'Fira Sans', 'DejaVu Sans', sans-serif";
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
type L = { lf: number; dur: number; fps: number; platform: Platform };
const sp = (lf: number, fps: number, delay = 0, stiffness = 220, damping = 14) => spring({ frame: lf - delay, fps, config: { stiffness, damping } });
const sec = (s: number, fps: number) => Math.round(s * fps);

const fitSize = (text: React.ReactNode, size: number, maxW = 840) => {
  const len = typeof text === "string" ? text.length : 0;
  return len ? Math.min(size, Math.floor(maxW / (0.64 * len + 1))) : size;
};
const Pill: React.FC<{ bg: string; color?: string; size?: number; children: React.ReactNode }> = ({ bg, color = C.ink, size = 46, children }) => {
  const fs = fitSize(children, size);
  return <div style={{ display: "inline-block", background: bg, color, fontFamily: BOLD, fontSize: fs, padding: `${fs * 0.22}px ${fs * 0.5}px`, borderRadius: 14, textAlign: "center", whiteSpace: "nowrap" }}>{children}</div>;
};

const Wordmark: React.FC<{ scale?: number }> = ({ scale = 1 }) => (
  <div style={{ display: "flex", alignItems: "center", gap: 16 * scale }}>
    <div style={{ width: 70 * scale, height: 70 * scale, borderRadius: "50%", overflow: "hidden", flexShrink: 0, boxShadow: "0 0 0 4px #ffffff" }}>
      <Img src={staticFile("logo.jpg")} style={{ width: "100%", height: "100%", objectFit: "cover", transform: "scale(1.04)" }} />
    </div>
    <Img src={staticFile("wordmark.png")} style={{ height: 34 * scale, filter: "brightness(0) invert(1)" }} />
  </div>
);

const CakeBar: React.FC<{ w: number }> = ({ w }) => (
  <svg width={w} height={w * 0.42} viewBox="0 0 500 210">
    <defs>
      <linearGradient id="sponge" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stopColor="#b97a4b" /><stop offset="1" stopColor="#8a5434" /></linearGradient>
      <linearGradient id="coat" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stopColor="#6b3e27" /><stop offset="1" stopColor="#3e2216" /></linearGradient>
    </defs>
    <rect x="20" y="70" width="460" height="120" rx="26" fill="url(#sponge)" />
    <rect x="20" y="118" width="460" height="22" fill="#e9d8c4" opacity="0.9" />
    <path d="M20 96 Q20 40 70 40 H430 Q480 40 480 96 V110 Q450 128 420 110 Q390 136 355 112 Q320 130 290 110 Q255 134 220 112 Q185 130 150 110 Q115 134 80 112 Q50 128 20 110 Z" fill="url(#coat)" />
    <ellipse cx="140" cy="62" rx="70" ry="8" fill="#ffffff" opacity="0.18" />
  </svg>
);

const Cube: React.FC<{ lf: number; at: number; x: number; fps: number; size?: number }> = ({ lf, at, x, fps, size = 150 }) => {
  const d = spring({ frame: lf - at, fps, config: { stiffness: 260, damping: 11 } });
  return (
    <div style={{ position: "absolute", left: x, top: interpolate(d, [0, 1], [-600, 0]), width: size, height: size, opacity: lf >= at ? 1 : 0 }}>
      <svg width={size} height={size} viewBox="0 0 100 100">
        <polygon points="50,6 92,26 50,46 8,26" fill="#ffffff" />
        <polygon points="8,26 50,46 50,94 8,74" fill="#e4e8e6" />
        <polygon points="92,26 50,46 50,94 92,74" fill="#c9cfcc" />
      </svg>
    </div>
  );
};

const Check: React.FC<{ ok: boolean }> = ({ ok }) => (
  <div style={{ width: 90, height: 90, borderRadius: "50%", background: ok ? C.ink : C.white, display: "flex", alignItems: "center", justifyContent: "center", flexShrink: 0 }}>
    <svg width={52} height={52} viewBox="0 0 24 24">
      {ok ? <path d="M4 12.5l5 5L20 6.5" fill="none" stroke="#ffffff" strokeWidth={3.4} strokeLinecap="round" strokeLinejoin="round" /> : <path d="M12 5v9M12 18.5v.5" stroke={C.red} strokeWidth={3.6} strokeLinecap="round" />}
    </svg>
  </div>
);

const PhotoCard: React.FC<{ src: string; lf: number; fps: number; top?: number; h?: number }> = ({ src, lf, fps, top = 800, h = 450 }) => {
  const k = spring({ frame: lf - 4, fps, config: { stiffness: 200, damping: 13 } });
  const wob = Math.sin(lf / 14) * 1.5;
  return (
    <div style={{ position: "absolute", top, left: 0, right: 0, display: "flex", justifyContent: "center", opacity: k, transform: `translateY(${interpolate(k, [0, 1], [80, 0])}px) rotate(${-3 + wob}deg) scale(${interpolate(k, [0, 1], [0.7, 1])})` }}>
      <div style={{ background: "#fff", borderRadius: 28, padding: 18, boxShadow: "0 18px 40px rgba(16,24,40,.28)", height: h, maxWidth: 760, display: "flex", alignItems: "center", justifyContent: "center" }}>
        <Img src={staticFile(src)} style={{ maxHeight: h - 36, maxWidth: 724, objectFit: "contain", borderRadius: 12 }} />
      </div>
    </div>
  );
};

// ---------- scenes ----------
const Hook: React.FC<L & { s: Extract<Seg, { type: "hook" }> }> = ({ lf, fps, s }) => {
  const a = sp(lf, fps, 0, 260, 11), b = sp(lf, fps, 6), c = sp(lf, fps, 16, 180, 12);
  const big = s.title.length > 22 ? 104 : s.title.length > 14 ? 130 : 170;
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ position: "absolute", top: 300, left: 90, right: 130, textAlign: "center", transform: `scale(${interpolate(a, [0, 1], [0.86, 1])})` }}>
        <div style={{ fontFamily: TITLE, fontSize: big, color: C.white, lineHeight: 0.95, textShadow: "0 8px 30px rgba(0,0,0,.35)" }}>{s.title}</div>
      </div>
      <div style={{ position: "absolute", top: 680, left: 90, right: 130, textAlign: "center", transform: `translateY(${interpolate(b, [0, 1], [60, 0])}px)`, opacity: b }}>
        <Pill bg={C.white} size={54}>{s.pill}</Pill>
      </div>
      {s.art === "cake" && (
        <div style={{ position: "absolute", top: 860, transform: `scale(${interpolate(c, [0, 1], [0.6, 1])}) rotate(${-6 + Math.sin(lf / 9) * 3}deg)` }}><CakeBar w={700} /></div>
      )}
    </AbsoluteFill>
  );
};

const Strike: React.FC<{ text: string; lf: number; at: number; fps: number }> = ({ text, lf, at, fps }) => {
  const appear = sp(lf, fps, at);
  const line = interpolate(lf, [at + 6, at + 14], [0, 100], clamp);
  return (
    <div style={{ position: "relative", fontFamily: TITLE, fontSize: 110, color: C.grey, opacity: appear, transform: `translateX(${interpolate(appear, [0, 1], [-80, 0])}px)` }}>
      {text}
      <div style={{ position: "absolute", left: -10, top: "52%", height: 14, width: `calc(${line}% + 20px)`, background: C.red, borderRadius: 7, transform: "rotate(-4deg)" }} />
    </div>
  );
};

const Ing1: React.FC<L & { s: Extract<Seg, { type: "ing1" }> }> = ({ lf, fps, s }) => {
  const wAt = s.wordAt !== undefined ? sec(s.wordAt - s.t, fps) : 6;
  const a = sp(lf, fps), big = sp(lf, fps, wAt, 300, 9), q = sp(lf, fps, 4, 260, 10);
  const shown = lf >= wAt;
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ position: "absolute", top: 300, opacity: a }}><Pill bg={C.ink} color={C.white} size={56}>{s.label ?? "INGRÉDIENT N°1"}</Pill></div>
      {!shown && <div style={{ position: "absolute", top: 400, fontFamily: TITLE, fontSize: 300, color: C.white, opacity: 0.9, transform: `scale(${interpolate(q, [0, 1], [0.4, 1]) * (1 + 0.04 * Math.sin(lf / 3))})` }}>?</div>}
      {shown && <div style={{ position: "absolute", top: 420, fontFamily: TITLE, fontSize: 250, color: C.white, transform: `scale(${interpolate(big, [0, 1], [0.3, 1])})` }}>{s.word}</div>}
      <div style={{ position: "absolute", top: 780, display: "flex", flexDirection: "column", gap: 10, alignItems: "center" }}>
        {(s.strikes ?? []).map((k) => <Strike key={k.text} text={k.text} lf={lf} at={sec(k.at - s.t, fps)} fps={fps} />)}
      </div>
    </AbsoluteFill>
  );
};

const BigNum: React.FC<L & { s: Extract<Seg, { type: "bignum" }> }> = ({ lf, fps, s }) => {
  const a = sp(lf, fps);
  const v = interpolate(lf, [2, 26], [0, s.value], { ...clamp, easing: Easing.out(Easing.cubic) });
  const card = s.card ? sp(lf, fps, sec(s.card.at - s.t, fps)) : 0;
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ position: "absolute", top: 300, textAlign: "center", opacity: a }}>
        <div style={{ fontFamily: TITLE, fontSize: (s.unit.length + String(s.value).length) > 6 ? 190 : 250, color: C.white, lineHeight: 1 }}>{v.toFixed(s.decimals ?? 0).replace(".", ",")} {s.unit}</div>
        <div style={{ fontFamily: TITLE, fontSize: s.sub.length > 26 ? 54 : 66, color: C.ink, maxWidth: 880, lineHeight: 1.1 }}>{s.sub}</div>
      </div>
      {s.card && (
        <div style={{ position: "absolute", top: 720, opacity: card, transform: `scale(${interpolate(card, [0, 1], [0.7, 1])})`, textAlign: "center" }}>
          <div style={{ background: C.white, borderRadius: 22, padding: "14px 40px" }}>
            <div style={{ fontFamily: TITLE, fontSize: 58, color: C.ink, lineHeight: 1.05 }}>{s.card.top}</div>
            <div style={{ fontFamily: TITLE, fontSize: 84, color: C.red, lineHeight: 1.05 }}>{s.card.bottom}</div>
          </div>
        </div>
      )}
    </AbsoluteFill>
  );
};

const Quiz: React.FC<L & { s: Extract<Seg, { type: "quiz" }> }> = ({ lf, fps, s }) => {
  const a = sp(lf, fps, 0, 260, 12);
  const cta = sp(lf, fps, sec(s.ctaAt - s.t, fps), 300, 10);
  const pulse = 1 + 0.05 * Math.sin(lf / 4);
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ position: "absolute", top: 270, opacity: a }}><Pill bg={C.ink} color={C.white} size={54}>QUIZ</Pill></div>
      <div style={{ position: "absolute", top: 380, left: 90, right: 130, textAlign: "center", fontFamily: TITLE, fontSize: s.question.length > 55 ? 68 : 86, color: C.white, lineHeight: 1.05, opacity: a, transform: `translateY(${interpolate(a, [0, 1], [40, 0])}px)` }}>{s.question}</div>
      {(() => { const long = s.options.some((o) => o.text.length > 5); return (
      <div style={{ position: "absolute", top: long ? 690 : 720, display: "flex", flexDirection: long ? "column" : "row", gap: long ? 18 : 40, alignItems: "center" }}>
        {s.options.map((o, i) => {
          const k = sp(lf, fps, sec(o.at - s.t, fps), 320, 10);
          return (
            <div key={i} style={{ minWidth: long ? 0 : 200, height: long ? 96 : 200, padding: long ? "0 36px" : "0 20px", borderRadius: long ? 24 : 34, background: C.white, color: C.ink, fontFamily: TITLE, fontSize: long ? (o.text.length > 20 ? 46 : 58) : o.text.length > 3 ? 70 : 120, display: "flex", alignItems: "center", justifyContent: "center", opacity: k, transform: `scale(${interpolate(k, [0, 1], [0.3, 1])})`, boxShadow: "0 12px 30px rgba(16,24,40,.25)" }}>{o.text}</div>
          );
        })}
      </div>); })()}
      <div style={{ position: "absolute", top: s.options.some((o) => o.text.length > 5) ? 1060 : 1000, opacity: cta, transform: `scale(${interpolate(cta, [0, 1], [0.5, 1]) * pulse})` }}>
        <div style={{ display: "flex", alignItems: "center", gap: 20, background: C.ink, color: C.white, fontFamily: TITLE, fontSize: 64, padding: "18px 44px", borderRadius: 60 }}>
          <svg width={64} height={64} viewBox="0 0 24 24"><path d="M4 5h16v10H9l-5 4z" fill="none" stroke="#ffffff" strokeWidth={2.4} strokeLinejoin="round" /></svg>
          RÉPONDS EN COMMENTAIRE
        </div>
      </div>
    </AbsoluteFill>
  );
};

const Cubes: React.FC<L & { s: Extract<Seg, { type: "cubes" }> }> = ({ lf, fps, s }) => {
  const a = sp(lf, fps, 0, 300, 10);
  const at = sec(s.at - s.t, fps);
  const n = Math.min(s.count, 6);
  const size = n > 4 ? 120 : 150, gap = 20, total = n * size + (n - 1) * gap, x0 = (1080 - total) / 2;
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ position: "absolute", top: 760, left: 0, right: 0, height: 200 }}>
        {Array.from({ length: n }).map((_, i) => <Cube key={i} lf={lf} at={at + i * 6} x={x0 + i * (size + gap)} fps={fps} size={size} />)}
      </div>
      <div style={{ position: "absolute", top: 290, opacity: a }}><Pill bg={C.ink} color={C.white} size={54}>{s.pill ?? "LA RÉPONSE"}</Pill></div>
      <div style={{ position: "absolute", top: 400, left: 90, right: 130, textAlign: "center", fontFamily: TITLE, fontSize: s.title.length > 20 ? 96 : 120, color: C.white, lineHeight: 1, transform: `scale(${interpolate(a, [0, 1], [0.6, 1])})` }}>{s.title}</div>
      {s.note && <div style={{ position: "absolute", top: 1000, fontFamily: TITLE, fontSize: 62, color: C.ink, opacity: interpolate(lf, [at + n * 6, at + n * 6 + 8], [0, 1], clamp) }}>{s.note}</div>}
    </AbsoluteFill>
  );
};

const Chips: React.FC<L & { s: Extract<Seg, { type: "chips" }> }> = ({ lf, fps, s }) => {
  const a = sp(lf, fps);
  const ex = s.extra ? sp(lf, fps, sec(s.extra.at - s.t, fps), 320, 10) : 0;
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ position: "absolute", top: 270, fontFamily: TITLE, fontSize: 110, color: C.white, opacity: a }}><span style={{ color: C.ink }}>{s.count}</span> {s.label}</div>
      <div style={{ position: "absolute", top: 420, display: "flex", flexDirection: "column", gap: 18 }}>
        {s.items.map((it, i) => {
          const k = sp(lf, fps, 3 + i * 4);
          return (
            <div key={i} style={{ display: "flex", alignItems: "center", gap: 26, width: 840, padding: "12px 26px", borderRadius: 20, background: C.soft, opacity: k, transform: `translateX(${interpolate(k, [0, 1], [-140, 0])}px)` }}>
              {it.code && <div style={{ fontFamily: TITLE, fontSize: 62, color: C.lime, width: 190 }}>{it.code}</div>}
              <div style={{ fontFamily: BODY, fontWeight: 700, fontSize: 42, color: C.white }}>{it.name}</div>
            </div>
          );
        })}
      </div>
      {s.extra && (
        <div style={{ position: "absolute", top: 1060, opacity: ex, transform: `scale(${interpolate(ex, [0, 1], [1.8, 1])}) rotate(-3deg)` }}>
          <Pill bg={C.red} color={C.white} size={60}>{s.extra.text}</Pill>
        </div>
      )}
    </AbsoluteFill>
  );
};

const NSC: [string, string][] = [["A", "#038141"], ["B", "#85BB2F"], ["C", "#FECB02"], ["D", "#EE8100"], ["E", "#E63E11"]];
const Scores: React.FC<L & { s: Extract<Seg, { type: "scores" }> }> = ({ lf, fps, s }) => {
  const a = sp(lf, fps), pick = sp(lf, fps, 6, 300, 9);
  const nova = s.novaAt !== undefined ? sp(lf, fps, sec(s.novaAt - s.t, fps), 300, 10) : 0;
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      {s.ns && <>
        <div style={{ position: "absolute", top: 290, fontFamily: TITLE, fontSize: 90, color: C.white, opacity: a }}>NUTRI-SCORE</div>
        <div style={{ position: "absolute", top: 460, display: "flex", alignItems: "center", gap: 10 }}>
          {NSC.map(([l, col]) => {
            const on = l === s.ns;
            return <div key={l} style={{ width: 130, height: 160, background: col, borderRadius: 20, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: TITLE, fontSize: 110, color: C.white, opacity: on ? 1 : interpolate(pick, [0, 1], [1, 0.35]), transform: `scale(${on ? interpolate(pick, [0, 1], [1, 1.3]) : 1})`, zIndex: on ? 2 : 1, boxShadow: on ? "0 0 0 8px #fff" : "none", margin: on ? "0 24px" : 0 }}>{l}</div>;
          })}
        </div>
      </>}
      {s.nova !== undefined && (
        <div style={{ position: "absolute", top: 820, opacity: nova, transform: `scale(${interpolate(nova, [0, 1], [1.8, 1])}) rotate(-3deg)` }}>
          <div style={{ background: s.nova === 4 ? C.red : C.ink, color: C.white, fontFamily: TITLE, fontSize: 62, padding: "14px 36px", borderRadius: 18 }}>NOVA {s.nova} · {["", "NON TRANSFORMÉ", "INGRÉDIENT CULINAIRE", "TRANSFORMÉ", "ULTRA-TRANSFORMÉ"][s.nova]}</div>
        </div>
      )}
    </AbsoluteFill>
  );
};

const Nuance: React.FC<L & { s: Extract<Seg, { type: "nuance" }> }> = ({ lf, fps, s }) => {
  const a = sp(lf, fps), l1 = sp(lf, fps, sec(s.okAt - s.t, fps)), l2 = sp(lf, fps, sec(s.warnAt - s.t, fps));
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ position: "absolute", top: 300, fontFamily: TITLE, fontSize: 96, color: C.white, opacity: a }}>{s.title ?? "ON INTERDIT ?"}</div>
      <div style={{ position: "absolute", top: 470, display: "flex", flexDirection: "column", gap: 50, width: 860 }}>
        <div style={{ display: "flex", alignItems: "center", gap: 28, opacity: l1, transform: `translateX(${interpolate(l1, [0, 1], [100, 0])}px)` }}>
          <Check ok /><div style={{ fontFamily: TITLE, fontSize: 64, color: C.white, lineHeight: 1.05 }}>{s.ok}</div>
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 28, opacity: l2, transform: `translateX(${interpolate(l2, [0, 1], [100, 0])}px)` }}>
          <Check ok={false} /><div style={{ fontFamily: TITLE, fontSize: 64, color: C.ink, lineHeight: 1.05 }}>{s.warn}</div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

const Alt: React.FC<L & { s: Extract<Seg, { type: "alt" }>; photo?: string }> = ({ lf, fps, s, photo }) => {
  const a = sp(lf, fps, 0, 260, 12), card = sp(lf, fps, 6);
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ position: "absolute", top: 280, opacity: a, transform: `scale(${interpolate(a, [0, 1], [0.6, 1])})` }}><Pill bg={C.ink} color={C.white} size={60}>L'ALTERNATIVE</Pill></div>
      <div style={{ position: "absolute", top: 420, left: 110, right: 150, background: C.white, borderRadius: 30, padding: "30px 36px", opacity: card, transform: `translateY(${interpolate(card, [0, 1], [60, 0])}px)`, boxShadow: "0 14px 40px rgba(16,24,40,.22)", display: "flex", alignItems: "center", gap: 24 }}>
        <div style={{ flex: 1 }}>
          <div style={{ fontFamily: TITLE, fontSize: photo ? 56 : 64, color: C.ink, lineHeight: 1.05 }}>{s.title}</div>
          {s.lines.map((l, i) => <div key={i} style={{ fontFamily: BODY, fontWeight: 700, fontSize: photo ? 36 : 42, color: "#3b4556", marginTop: 10 }}>{l}</div>)}
        </div>
        {photo && <Img src={staticFile(photo)} style={{ width: 220, height: 220, objectFit: "contain", flexShrink: 0 }} />}
      </div>
      <div style={{ position: "absolute", top: 820, display: "flex", flexDirection: "column", gap: 22, alignItems: "center" }}>
        {s.stats.map((k, i) => {
          const v = sp(lf, fps, sec(k.at - s.t, fps), 320, 10);
          return <div key={i} style={{ opacity: v, transform: `scale(${interpolate(v, [0, 1], [0.4, 1])})` }}><Pill bg={C.ink} color={C.white} size={64}>{k.text}</Pill></div>;
        })}
      </div>
    </AbsoluteFill>
  );
};

const Tip: React.FC<L & { s: Extract<Seg, { type: "tip" }> }> = ({ lf, fps, s }) => {
  const a = sp(lf, fps, 0, 260, 12);
  const st = s.stamp ? sp(lf, fps, sec(s.stamp.at - s.t, fps), 320, 10) : 0;
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ position: "absolute", top: 270, opacity: a }}><Pill bg={C.white} size={54}>{s.label ?? "💡 L'ASTUCE"}</Pill></div>
      <div style={{ position: "absolute", top: 380, left: 90, right: 130, textAlign: "center", fontFamily: TITLE, fontSize: s.title.length > 22 ? 78 : 96, color: C.white, lineHeight: 1.02, opacity: a }}>{s.title}</div>
      <div style={{ position: "absolute", top: s.title.length > 22 ? 640 : 600, display: "flex", flexDirection: "column", gap: 18, alignItems: "center" }}>
        {s.items.map((it, i) => {
          const k = sp(lf, fps, sec(it.at - s.t, fps), 300, 12);
          return <div key={i} style={{ fontFamily: TITLE, fontSize: it.text.length > 22 ? 52 : 70, color: C.white, background: C.soft, maxWidth: 860, textAlign: "center", padding: "8px 40px", borderRadius: 18, opacity: k, transform: `translateX(${interpolate(k, [0, 1], [i % 2 ? 160 : -160, 0])}px)` }}>{it.text}</div>;
        })}
      </div>
      {s.stamp && (
        <div style={{ position: "absolute", top: 1110, opacity: st, transform: `rotate(-6deg) scale(${interpolate(st, [0, 1], [2.2, 1])})` }}>
          <div style={{ border: `10px solid ${C.red}`, color: C.red, fontFamily: TITLE, fontSize: 80, padding: "4px 30px", borderRadius: 18, background: "rgba(255,255,255,.95)" }}>{s.stamp.text}</div>
        </div>
      )}
    </AbsoluteFill>
  );
};


const Statement: React.FC<L & { s: Extract<Seg, { type: "statement" }> }> = ({ lf, fps, s }) => {
  const a = sp(lf, fps, 0, 260, 11), t = sp(lf, fps, 3, 280, 12);
  const sub = sp(lf, fps, s.subAt !== undefined ? sec(s.subAt - s.t, fps) : 10);
  const st = s.stamp ? sp(lf, fps, sec(s.stamp.at - s.t, fps), 320, 10) : 0;
  const n = s.title.length, fs = n <= 10 ? 170 : n <= 16 ? 140 : n <= 26 ? 112 : n <= 40 ? 92 : 76;
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      {s.pill && <div style={{ position: "absolute", top: s.sub ? 330 : 400, opacity: a }}><Pill bg={C.ink} color={C.white} size={54}>{s.pill}</Pill></div>}
      <div style={{ position: "absolute", top: (s.pill ? 440 : 400) + (s.sub ? 0 : 70), left: 90, right: 130, textAlign: "center", fontFamily: TITLE, fontSize: fs, color: C.white, lineHeight: 1.0, transform: `scale(${interpolate(t, [0, 1], [0.6, 1])})`, opacity: t, textShadow: "0 8px 30px rgba(0,0,0,.25)" }}>{s.title}</div>
      {s.sub && <div style={{ position: "absolute", top: 900, left: 110, right: 150, textAlign: "center", opacity: sub, transform: `translateY(${interpolate(sub, [0, 1], [40, 0])}px)` }}>
        <div style={{ display: "inline-block", background: C.white, color: C.ink, fontFamily: TITLE, fontSize: s.sub.length > 30 ? 54 : 66, lineHeight: 1.08, padding: "16px 34px", borderRadius: 22 }}>{s.sub}</div>
      </div>}
      {s.stamp && <div style={{ position: "absolute", top: 1100, opacity: st, transform: `rotate(-6deg) scale(${interpolate(st, [0, 1], [2.2, 1])})` }}>
        <div style={{ border: `10px solid ${C.red}`, color: C.red, fontFamily: TITLE, fontSize: s.stamp.text.length > 16 ? 60 : 80, padding: "4px 30px", borderRadius: 18, background: "rgba(255,255,255,.95)" }}>{s.stamp.text}</div>
      </div>}
    </AbsoluteFill>
  );
};

const Bars: React.FC<L & { s: Extract<Seg, { type: "bars" }> }> = ({ lf, fps, s }) => {
  const a = sp(lf, fps);
  const max = Math.max(...s.rows.map((r) => r.value));
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ position: "absolute", top: 290, left: 90, right: 130, textAlign: "center", fontFamily: TITLE, fontSize: s.title.length > 20 ? 80 : 100, color: C.white, opacity: a, lineHeight: 1 }}>{s.title}</div>
      <div style={{ position: "absolute", top: s.title.length > 20 ? 500 : 460, display: "flex", flexDirection: "column", gap: 26, width: 860 }}>
        {s.rows.map((r, i) => {
          const at = sec(r.at - s.t, fps);
          const k = sp(lf, fps, at);
          const w = interpolate(lf, [at, at + 18], [0, Math.max(0.04, r.value / max)], { ...clamp, easing: Easing.out(Easing.cubic) });
          const val = interpolate(lf, [at, at + 18], [0, r.value], clamp);
          const dec = r.value % 1 !== 0 ? 1 : 0;
          return (
            <div key={i} style={{ opacity: k }}>
              <div style={{ display: "flex", justifyContent: "space-between", fontFamily: TITLE, fontSize: 52, color: r.hot ? C.ink : C.white }}>
                <span>{r.label}</span><span>{val.toFixed(dec).replace(".", ",")} {s.unit}</span>
              </div>
              <div style={{ height: 40, borderRadius: 20, background: "rgba(16,24,40,.18)", marginTop: 6 }}>
                <div style={{ height: 40, borderRadius: 20, width: `${w * 100}%`, background: r.hot ? C.red : C.ink }} />
              </div>
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

const Cta: React.FC<L> = ({ lf, fps, platform }) => {
  const a = sp(lf, fps, 0, 260, 11), b = sp(lf, fps, 10);
  const bounce = Math.abs(Math.sin(lf / 7)) * 26;
  const label = platform === "instagram" ? "COMMENTE 💬" : platform === "tiktok" ? "LIEN EN BIO" : "LIEN SUR MA CHAÎNE";
  const sub = platform === "instagram" ? "JE T'ENVOIE LE GUIDE EN DM" : platform === "tiktok" ? "" : "CLIQUE SUR LE NOM DE LA CHAÎNE";
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ position: "absolute", top: 300, textAlign: "center", opacity: a, transform: `scale(${interpolate(a, [0, 1], [0.8, 1])})` }}>
        <div style={{ fontFamily: TITLE, fontSize: 84, color: C.white, lineHeight: 1.05 }}>DÉCRYPTE N'IMPORTE<br />QUELLE ÉTIQUETTE</div>
        <div style={{ marginTop: 26 }}><Pill bg={C.white} size={64}>LE GUIDE GRATUIT</Pill></div>
      </div>
      <div style={{ position: "absolute", top: 760, display: "flex", flexDirection: "column", alignItems: "center", opacity: b }}>
        {platform === "tiktok" && (
          <svg width={120} height={150} viewBox="0 0 60 75" style={{ transform: `translateY(${-bounce}px)` }}><path d="M30 4 L56 34 H40 V72 H20 V34 H4 Z" fill={C.ink} /></svg>
        )}
        <div style={{ marginTop: 20, background: C.ink, color: C.white, fontFamily: TITLE, fontSize: platform === "youtube" ? 70 : 92, padding: "18px 56px", borderRadius: 60, transform: `scale(${1 + 0.04 * Math.sin(lf / 4)})` }}>{label}</div>
        {sub && <div style={{ marginTop: 22, fontFamily: TITLE, fontSize: 50, color: C.ink }}>{sub}</div>}
      </div>
    </AbsoluteFill>
  );
};

const Caption: React.FC<{ caps: [number, string][]; bubble?: boolean; plain?: boolean }> = ({ caps, bubble, plain }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  let idx = 0;
  if (!caps.length) return null;
  for (let i = 0; i < caps.length; i++) if (frame >= Math.round(caps[i][0] * fps)) idx = i;
  const start = Math.round(caps[idx][0] * fps);
  const txt = caps[idx][1];
  const pop = spring({ frame: frame - start, fps, config: { stiffness: 320, damping: 16 } });
  return (
    <div style={{ position: "absolute", left: bubble ? 320 : 90, right: 130, top: 1290, height: 250, display: "flex", alignItems: "center", justifyContent: bubble ? "flex-start" : "center" }}>
      {plain ? <div style={{ fontFamily: BOLD, fontSize: 58, lineHeight: 1.15, color: "#fff", textAlign: "center", textShadow: "0 0 3px #000, 0 3px 10px rgba(0,0,0,.9), 0 0 18px rgba(0,0,0,.6)", transform: `scale(${interpolate(pop, [0, 1], [0.92, 1])})` }}>{txt}</div> :
      <div style={{ position: "relative", fontFamily: BOLD, fontSize: bubble ? (txt.length > 50 ? 38 : 44) : txt.length > 60 ? 44 : 52, lineHeight: 1.18, color: bubble ? C.ink : C.white, textAlign: bubble ? "left" : "center", background: bubble ? "#ffffff" : "rgba(16,24,40,.88)", padding: "14px 24px", borderRadius: bubble ? 26 : 18, boxShadow: bubble ? "0 10px 24px rgba(16,24,40,.22)" : "none", transform: `scale(${interpolate(pop, [0, 1], [0.92, 1])})`, transformOrigin: "left center" }}>
        {bubble && <div style={{ position: "absolute", left: -22, top: "50%", marginTop: -14, width: 0, height: 0, borderTop: "14px solid transparent", borderBottom: "14px solid transparent", borderRight: "24px solid #ffffff" }} />}
        {txt}
      </div>}
    </div>
  );
};

export const Reel: React.FC<ReelProps> = (p) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const ctaT = p.voiceDur + p.gap;
  const segs: Seg[] = [...p.segs, { type: "cta", t: ctaT }];
  const t = frame / fps;
  let i = 0;
  for (let k = 0; k < segs.length; k++) if (t >= segs[k].t) i = k;
  const s = segs[i];
  const segStart = sec(s.t, fps);
  const segEnd = i + 1 < segs.length ? sec(segs[i + 1].t, fps) : durationInFrames;
  const lf = frame - segStart, dur = segEnd - segStart;
  const l: L = { lf, dur, fps, platform: p.platform };
  const punch = spring({ frame: lf, fps, config: { stiffness: 260, damping: 18 } });
  const flash = interpolate(lf, [0, 3], [0.3, 0], clamp);
  const glowY = 40 + 10 * Math.sin(frame / 50);
  const cta = p.ctaFiles[p.platform];
  const caps: [number, string][] = [...p.caps, ...cta.caps.map(([a, b]) => [a + ctaT, b] as [number, string])];
  const ctaF = sec(ctaT, fps);
  const aisle = !!p.v2 && i === 0 && s.type !== "cta";
  const envArr = frame < ctaF ? (p.env ?? []) : (p.ctaEnv?.[p.platform] ?? []);
  const talk = Math.min(1, envArr[frame < ctaF ? frame : frame - ctaF] ?? 0);
  const moodOf = (ty: string): Mood => (["chips", "cubes", "bignum", "scores", "bars"].includes(ty) ? "shock" : ty === "alt" || ty === "cta" ? "happy" : ty === "quiz" || ty === "nuance" ? "think" : ty === "hook" ? (t > (p.revealAt ?? 1.5) ? "shock" : "think") : ty === "statement" && /RISQUE|CANCER|MALADIE|DIABÈTE|ÉTUDE|CŒUR/.test(((s as { title?: string; pill?: string }).title ?? "") + ((s as { pill?: string }).pill ?? "")) ? "shock" : "neutral");
  const mood = moodOf(s.type);
  const sticker = (p.stickers ?? []).filter((x) => t >= x.t && t < x.t + 2.0).slice(-1)[0];
  let scene: React.ReactNode = null;
  switch (s.type) {
    case "hook": scene = <Hook {...l} s={s} />; break;
    case "ing1": scene = <Ing1 {...l} s={s} />; break;
    case "bignum": scene = <BigNum {...l} s={s} />; break;
    case "quiz": scene = <Quiz {...l} s={s} />; break;
    case "cubes": scene = <Cubes {...l} s={s} />; break;
    case "chips": scene = <Chips {...l} s={s} />; break;
    case "scores": scene = <Scores {...l} s={s} />; break;
    case "nuance": scene = <Nuance {...l} s={s} />; break;
    case "alt": scene = <Alt {...l} s={s} photo={p.altPhoto} />; break;
    case "tip": scene = <Tip {...l} s={s} />; break;
    case "statement": scene = <Statement {...l} s={s} />; break;
    case "bars": scene = <Bars {...l} s={s} />; break;
    case "cta": scene = <Cta {...l} />; break;
  }
  return (
    <AbsoluteFill style={{ background: C.bg }}>
      <style>{SYM_CSS}</style>
      <AbsoluteFill style={{ background: `radial-gradient(circle at 50% ${glowY}%, rgba(255,255,255,.22), rgba(255,255,255,0) 60%)` }} />
      {aisle ? (
        p.aisleClip ? <RealAisle lf={lf} fps={fps} clip={p.aisleClip} photo={p.photo} revealAt={p.revealAt ?? 1.5} title={p.hookTitle ?? (s.type === "hook" ? s.title : "")} pill={p.revealPill} /> :
        <Aisle lf={lf} fps={fps} photo={p.photo} revealAt={p.revealAt ?? 1.5} title={p.hookTitle ?? (s.type === "hook" ? s.title : "")} pill={p.revealPill} />
      ) : (
        <AbsoluteFill style={{ transform: `scale(${interpolate(punch, [0, 1], [1.07, 1])})` }}>{scene}{!p.v2 && i === 0 && p.photo && s.type !== "cta" && <PhotoCard src={p.photo} lf={lf} fps={fps} top={s.type === "hook" ? 790 : 720} h={s.type === "hook" ? 460 : 520} />}</AbsoluteFill>
      )}
      <div style={{ position: "absolute", top: 150, left: 90 }}><Wordmark scale={0.9} /></div>
      {p.v2 && sticker && <div style={{ position: "absolute", left: 0, right: 0, top: 900, display: "flex", justifyContent: "center", transform: "scale(1.45)" }}><Sticker name={sticker.icon} lf={frame - sec(sticker.t, fps)} fps={fps} dur={sec(2.0, fps)} /></div>}
      {p.v2 && !aisle && <div style={{ position: "absolute", left: 40, top: 1270 }}><Mascot frame={frame} fps={fps} talk={talk} mood={mood} size={270} moodStart={segStart} /></div>}
      <Caption caps={caps} bubble={p.v2 && !aisle} plain={!!p.aisleClip && aisle} />
      <Audio src={staticFile(p.voice)} />
      <Sequence from={sec(ctaT, fps)}><Audio src={staticFile(cta.file)} /></Sequence>
      {!p.v2 && <div style={{ position: "absolute", top: 1552, left: 90, right: 130, textAlign: "center", fontFamily: BODY, fontSize: 26, color: C.grey }}>{p.source}</div>}
      {frame < sec(ctaT, fps) && <div style={{ position: "absolute", top: 0, left: 0, height: 10, width: `${Math.min(1, frame / sec(ctaT, fps)) * 100}%`, background: C.ink }} />}
      <AbsoluteFill style={{ background: "#fff", opacity: i === 0 ? 0 : flash }} />
      {p.showSafe && (
        <AbsoluteFill>
          <div style={{ position: "absolute", left: 90, top: 260, width: 900, height: 1400, outline: "3px dashed #39d" }} />
          <div style={{ position: "absolute", bottom: 0, left: 0, right: 0, height: 320, background: "rgba(255,0,0,.18)" }} />
          <div style={{ position: "absolute", top: 120, bottom: 320, right: 0, width: 120, background: "rgba(255,128,0,.15)" }} />
        </AbsoluteFill>
      )}
    </AbsoluteFill>
  );
};
