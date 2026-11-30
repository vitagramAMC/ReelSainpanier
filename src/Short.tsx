import React from "react";
import {
  AbsoluteFill,
  Audio,
  Sequence,
  Img,
  staticFile,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
  Easing,
} from "remotion";

export const FPS = 30;
export const TOTAL_SEC = 70.8;
export const CTA_AT = 70.0;
export const DUR_BIO = 76.6;
export const DUR_YT = 77.1;

// Segment starts (seconds). Replaced by the real pauses of the voice-over once it is available.
const DEFAULT_STARTS = [0, 5.45, 11.3, 20.85, 30.35, 40.5, 44.1, 49.55, 54.9, 65.65, 69.85];

const C = {
  bg: "#76C713",
  green: "#101828", // accent (navy SainPanier) on the green background
  greenDark: "#3f6e1c",
  yellow: "#ffffff", // highlight
  red: "#E63946",
  white: "#ffffff",
  grey: "rgba(16,24,40,.78)",
  ink: "#101828",
  choco: "#5a3524",
  chocoLight: "#5a3524",
};
const TITLE = "Anton, 'Archivo Black', sans-serif";
const BOLD = "'Archivo Black', Anton, sans-serif";
const BODY = "'Fira Sans', 'DejaVu Sans', sans-serif";

// Captions with start times (seconds), aligned on the pauses of the voice-over.
const CAPS: [number, string][] = [
  [0, "Le Kinder Délice, tu le mets dans le cartable de tes enfants ?"],
  [3.1, "Attends de voir ce qu'il y a vraiment dedans."],
  [5.45, "Premier ingrédient de la liste : le sucre."],
  [8.1, "Pas la farine. Pas les œufs."],
  [10.0, "Le sucre."],
  [11.3, "Sur une étiquette, les ingrédients sont classés du plus présent au moins présent."],
  [15.75, "La farine ? 6,5 % seulement."],
  [18.65, "Les œufs ? 2,5 %."],
  [20.85, "Juste après le sucre : des graisses végétales, dont de l'huile de palme."],
  [25.1, "Puis du sirop de glucose-fructose…"],
  [27.4, "autrement dit, encore du sucre, sous un autre nom."],
  [30.35, "41 g de sucre pour 100 g."],
  [33.9, "Une seule barre de 39 g, c'est 16 g de sucre."],
  [37.4, "Environ 3 morceaux de sucre, rien que pour le goûter."],
  [40.5, "Et le cacao ? À peine 5,5 % au total."],
  [44.1, "On compte aussi 5 additifs,"],
  [46.0, "dont le glycérol : un humectant qui garde le gâteau moelleux."],
  [49.55, "Nutri-Score : E. La pire note."],
  [52.55, "Et il est classé ultra-transformé."],
  [54.9, "Alors, on interdit tout ? Non."],
  [57.25, "Un goûter plaisir de temps en temps, ce n'est pas un drame."],
  [59.95, "Mais tous les jours… un gâteau au yaourt fait maison, avec moins de sucre, fera beaucoup mieux l'affaire."],
  [65.65, "Abonne-toi à SainPanier :"],
  [67.1, "on décrypte ce qu'il y a vraiment dans ton caddie."],
  [70.0, "Et pour apprendre à décrypter n'importe quelle étiquette toi-même,"],
];
const LAST_BIO = "c'est gratuit : clique sur le lien dans ma bio.";
const LAST_YT = "c'est gratuit : le lien est en commentaire épinglé.";

type P = { lf: number; dur: number; yt?: boolean }; // local frame, segment duration in frames

const useSp = (lf: number, delay = 0, stiffness = 220, damping = 14) => {
  const { fps } = useVideoConfig();
  return spring({ frame: lf - delay, fps, config: { stiffness, damping } });
};

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// ---------- shared pieces ----------
const Cart: React.FC<{ size: number; color?: string }> = ({ size, color = C.white }) => (
  <svg width={size} height={size} viewBox="0 0 64 64">
    <path d="M4 10h9l7 30h30l6-22H17" fill="none" stroke={color} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" />
    <circle cx={24} cy={52} r={5} fill={color} />
    <circle cx={46} cy={52} r={5} fill={color} />
  </svg>
);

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
      <linearGradient id="sponge" x1="0" x2="0" y1="0" y2="1">
        <stop offset="0" stopColor="#b97a4b" />
        <stop offset="1" stopColor="#8a5434" />
      </linearGradient>
      <linearGradient id="coat" x1="0" x2="0" y1="0" y2="1">
        <stop offset="0" stopColor="#6b3e27" />
        <stop offset="1" stopColor="#3e2216" />
      </linearGradient>
    </defs>
    <rect x="20" y="70" width="460" height="120" rx="26" fill="url(#sponge)" />
    <rect x="20" y="118" width="460" height="22" fill="#e9d8c4" opacity="0.9" />
    <path d="M20 96 Q20 40 70 40 H430 Q480 40 480 96 V110 Q450 128 420 110 Q390 136 355 112 Q320 130 290 110 Q255 134 220 112 Q185 130 150 110 Q115 134 80 112 Q50 128 20 110 Z" fill="url(#coat)" />
    <ellipse cx="140" cy="62" rx="70" ry="8" fill="#ffffff" opacity="0.18" />
  </svg>
);

const Pill: React.FC<{ bg: string; color?: string; children: React.ReactNode; size?: number }> = ({ bg, color = "#111", children, size = 46 }) => (
  <div style={{ display: "inline-block", background: bg, color, fontFamily: BOLD, fontSize: size, padding: `${size * 0.22}px ${size * 0.5}px`, borderRadius: 14 }}>{children}</div>
);

// ---------- scenes ----------
const S1: React.FC<P> = ({ lf }) => {
  const a = useSp(lf, 0, 260, 11);
  const b = useSp(lf, 8);
  const c = useSp(lf, 22, 180, 12);
  const wob = Math.sin(lf / 9) * 3;
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ position: "absolute", top: 300, transform: `scale(${interpolate(a, [0, 1], [0.86, 1])})`, textAlign: "center" }}>
        <div style={{ fontFamily: TITLE, fontSize: 170, color: C.white, lineHeight: 0.95, textShadow: "0 8px 30px rgba(0,0,0,.6)" }}>KINDER<br />DÉLICE</div>
      </div>
      <div style={{ position: "absolute", top: 660, transform: `translateY(${interpolate(b, [0, 1], [60, 0])}px)` }}>
        <Pill bg={C.yellow} size={46}>CE QU'IL Y A VRAIMENT DEDANS</Pill>
      </div>
      <div style={{ position: "absolute", top: 820, transform: `scale(${interpolate(c, [0, 1], [0.6, 1])}) rotate(${-6 + wob}deg)` }}>
        <CakeBar w={760} />
      </div>
      <div style={{ position: "absolute", top: 790, right: 150, transform: `scale(${1 + 0.08 * Math.sin(lf / 5)})` }}>
        <div style={{ width: 120, height: 120, borderRadius: "50%", background: C.red, color: C.white, fontFamily: TITLE, fontSize: 92, display: "flex", alignItems: "center", justifyContent: "center", boxShadow: "0 10px 30px rgba(230,57,70,.5)" }}>!</div>
      </div>
    </AbsoluteFill>
  );
};

const Strike: React.FC<{ text: string; lf: number; at: number }> = ({ text, lf, at }) => {
  const appear = useSp(lf, at);
  const line = interpolate(lf, [at + 6, at + 14], [0, 100], clamp);
  return (
    <div style={{ position: "relative", fontFamily: TITLE, fontSize: 110, color: C.grey, opacity: appear, transform: `translateX(${interpolate(appear, [0, 1], [-80, 0])}px)` }}>
      {text}
      <div style={{ position: "absolute", left: -10, top: "52%", height: 14, width: `calc(${line}% + 20px)`, background: C.red, borderRadius: 7, transform: "rotate(-4deg)" }} />
    </div>
  );
};

const S2: React.FC<P> = ({ lf, dur }) => {
  const a = useSp(lf, 0);
  const big = useSp(lf, 10, 300, 9);
  const back = useSp(lf, Math.round(dur * 0.8), 300, 10);
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ position: "absolute", top: 300, opacity: a }}><Pill bg={C.green} color={C.white} size={56}>INGRÉDIENT N°1</Pill></div>
      <div style={{ position: "absolute", top: 420, fontFamily: TITLE, fontSize: 260, color: C.yellow, transform: `scale(${interpolate(big, [0, 1], [0.3, 1]) * (1 + 0.1 * back)})`, textShadow: "0 10px 40px rgba(255,214,10,.35)" }}>SUCRE</div>
      <div style={{ position: "absolute", top: 780, display: "flex", flexDirection: "column", gap: 10, alignItems: "center" }}>
        <Strike text="FARINE" lf={lf} at={Math.round(dur * 0.47)} />
        <Strike text="ŒUFS" lf={lf} at={Math.round(dur * 0.64)} />
      </div>
    </AbsoluteFill>
  );
};

const Bar: React.FC<{ label: string; pct: number; lf: number; at: number; color: string }> = ({ label, pct, lf, at, color }) => {
  const p = interpolate(lf, [at, at + 24], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const show = useSp(lf, at - 4);
  return (
    <div style={{ width: 860, opacity: show, transform: `translateY(${interpolate(show, [0, 1], [40, 0])}px)` }}>
      <div style={{ display: "flex", justifyContent: "space-between", fontFamily: TITLE, fontSize: 80, color: C.white }}>
        <span>{label}</span>
        <span style={{ color }}>{(pct * p).toFixed(1).replace(".", ",")} %</span>
      </div>
      <div style={{ height: 46, background: "rgba(16,24,40,.22)", borderRadius: 23, overflow: "hidden", marginTop: 10 }}>
        <div style={{ height: "100%", width: `${Math.max(pct * p, 0.6)}%`, background: color, borderRadius: 23 }} />
      </div>
    </div>
  );
};

const S3: React.FC<P> = ({ lf, dur }) => {
  const a = useSp(lf, 0);
  const arrow = interpolate(lf, [6, 40], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ position: "absolute", top: 290, textAlign: "center", opacity: a, transform: `scale(${interpolate(a, [0, 1], [0.9, 1])})` }}>
        <div style={{ fontFamily: TITLE, fontSize: 76, color: C.white, lineHeight: 1.1 }}>SUR L'ÉTIQUETTE,<br />L'ORDRE COMPTE</div>
      </div>
      <div style={{ position: "absolute", top: 500, display: "flex", alignItems: "center", gap: 24, opacity: arrow }}>
        <Pill bg={C.white} size={40}>+ PRÉSENT</Pill>
        <div style={{ width: 260 * arrow, height: 12, background: C.green, borderRadius: 6 }} />
        <div style={{ width: 0, height: 0, borderTop: "22px solid transparent", borderBottom: "22px solid transparent", borderLeft: `34px solid ${C.green}` }} />
        <Pill bg="rgba(16,24,40,.35)" color={C.white} size={40}>– PRÉSENT</Pill>
      </div>
      <div style={{ position: "absolute", top: 680, display: "flex", flexDirection: "column", gap: 70 }}>
        <Bar label="FARINE" pct={6.5} lf={lf} at={Math.round(dur * 0.5)} color={C.yellow} />
        <Bar label="ŒUFS" pct={2.5} lf={lf} at={Math.round(dur * 0.78)} color={C.red} />
      </div>
    </AbsoluteFill>
  );
};

const Rank: React.FC<{ n: number; title: string; sub?: string; lf: number; at: number; hot?: boolean }> = ({ n, title, sub, lf, at, hot }) => {
  const s = useSp(lf, at);
  return (
    <div style={{ display: "flex", alignItems: "center", gap: 28, width: 880, opacity: s, transform: `translateX(${interpolate(s, [0, 1], [120, 0])}px)` }}>
      <div style={{ width: 120, height: 120, borderRadius: 24, background: hot ? C.yellow : C.green, color: hot ? C.ink : C.white, fontFamily: TITLE, fontSize: 80, display: "flex", alignItems: "center", justifyContent: "center", flexShrink: 0 }}>{n}</div>
      <div>
        <div style={{ fontFamily: TITLE, fontSize: 64, color: C.white, lineHeight: 1.02 }}>{title}</div>
        {sub && <div style={{ fontFamily: BODY, fontWeight: 700, fontSize: 40, color: C.grey, marginTop: 4 }}>{sub}</div>}
      </div>
    </div>
  );
};

const S4: React.FC<P> = ({ lf, dur }) => {
  const stampAt = Math.round(dur * 0.76);
  const st = useSp(lf, stampAt, 320, 10);
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ position: "absolute", top: 300, display: "flex", flexDirection: "column", gap: 48 }}>
        <Rank n={1} title="SUCRE" lf={lf} at={0} hot />
        <Rank n={2} title="GRAISSES VÉGÉTALES" sub="dont huile de palme" lf={lf} at={Math.round(dur * 0.15)} />
        <Rank n={3} title="SIROP DE GLUCOSE-FRUCTOSE" lf={lf} at={Math.round(dur * 0.46)} />
      </div>
      <div style={{ position: "absolute", top: 930, opacity: st, transform: `rotate(-7deg) scale(${interpolate(st, [0, 1], [2.2, 1])})` }}>
        <div style={{ border: `10px solid ${C.red}`, color: C.red, fontFamily: TITLE, fontSize: 92, padding: "6px 34px", borderRadius: 18, background: "rgba(255,255,255,.92)" }}>= ENCORE DU SUCRE</div>
      </div>
    </AbsoluteFill>
  );
};

const Cube: React.FC<{ lf: number; at: number; x: number }> = ({ lf, at, x }) => {
  const { fps } = useVideoConfig();
  const d = spring({ frame: lf - at, fps, config: { stiffness: 260, damping: 11 } });
  return (
    <div style={{ position: "absolute", left: x, top: interpolate(d, [0, 1], [-600, 0]), width: 170, height: 170, opacity: lf >= at ? 1 : 0 }}>
      <svg width={170} height={170} viewBox="0 0 100 100">
        <polygon points="50,6 92,26 50,46 8,26" fill="#ffffff" />
        <polygon points="8,26 50,46 50,94 8,74" fill="#e4e8e6" />
        <polygon points="92,26 50,46 50,94 92,74" fill="#c9cfcc" />
      </svg>
    </div>
  );
};

const S5: React.FC<P> = ({ lf, dur }) => {
  const a = useSp(lf, 0);
  const n = Math.round(interpolate(lf, [2, 30], [0, 41], clamp));
  const t2 = Math.round(dur * 0.34);
  const b = useSp(lf, t2);
  const t3 = Math.round(dur * 0.71);
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ position: "absolute", top: 280, textAlign: "center", opacity: a }}>
        <div style={{ fontFamily: TITLE, fontSize: 230, color: C.yellow, lineHeight: 1 }}>{n} g</div>
        <div style={{ fontFamily: TITLE, fontSize: 62, color: C.white }}>DE SUCRE POUR 100 g</div>
      </div>
      <div style={{ position: "absolute", top: 650, opacity: b, transform: `scale(${interpolate(b, [0, 1], [0.7, 1])})`, textAlign: "center" }}>
        <div style={{ background: C.white, borderRadius: 22, padding: "14px 40px" }}><div style={{ fontFamily: TITLE, fontSize: 58, color: "#111", lineHeight: 1.05 }}>1 BARRE (39 g)</div><div style={{ fontFamily: TITLE, fontSize: 84, color: C.red, lineHeight: 1.05 }}>= 16 g DE SUCRE</div></div>
      </div>
      <div style={{ position: "absolute", top: 880, left: 0, right: 0, height: 200 }}>
        <Cube lf={lf} at={t3} x={230} />
        <Cube lf={lf} at={t3 + 6} x={455} />
        <Cube lf={lf} at={t3 + 12} x={680} />
      </div>
      <div style={{ position: "absolute", top: 1080, fontFamily: TITLE, fontSize: 70, color: C.white, opacity: interpolate(lf, [t3 + 14, t3 + 22], [0, 1], clamp) }}>≈ 3 MORCEAUX DE SUCRE</div>
    </AbsoluteFill>
  );
};

const S6: React.FC<P> = ({ lf }) => {
  const a = useSp(lf, 0);
  const p = interpolate(lf, [6, 40], [0, 5.5], { ...clamp, easing: Easing.out(Easing.cubic) });
  const R = 230, circ = 2 * Math.PI * R;
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ position: "absolute", top: 290, fontFamily: TITLE, fontSize: 110, color: C.white, opacity: a }}>ET LE CACAO ?</div>
      <div style={{ position: "absolute", top: 450, transform: `scale(${interpolate(a, [0, 1], [0.8, 1])})` }}>
        <svg width={560} height={560} viewBox="0 0 560 560">
          <circle cx={280} cy={280} r={R} fill="none" stroke="rgba(16,24,40,.22)" strokeWidth={70} />
          <circle cx={280} cy={280} r={R} fill="none" stroke={C.chocoLight} strokeWidth={70} strokeDasharray={`${(p / 100) * circ} ${circ}`} transform="rotate(-90 280 280)" strokeLinecap="butt" />
        </svg>
        <div style={{ position: "absolute", inset: 0, display: "flex", alignItems: "center", justifyContent: "center", flexDirection: "column" }}>
          <div style={{ fontFamily: TITLE, fontSize: 150, color: C.white, lineHeight: 1 }}>{p.toFixed(1).replace(".", ",")} %</div>
          <div style={{ fontFamily: TITLE, fontSize: 48, color: C.grey }}>AU TOTAL</div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

const ADD = [
  ["E322", "Lécithines"],
  ["E422", "Glycérol"],
  ["E471", "Mono- et diglycérides"],
  ["E500", "Carbonates de sodium"],
  ["E503", "Carbonates d'ammonium"],
];

const S7: React.FC<P> = ({ lf, dur }) => {
  const a = useSp(lf, 0);
  const focus = interpolate(lf, [Math.round(dur * 0.4), Math.round(dur * 0.4) + 10], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ position: "absolute", top: 280, fontFamily: TITLE, fontSize: 104, color: C.white, opacity: a }}>
        <span style={{ color: C.yellow }}>5</span> ADDITIFS
      </div>
      <div style={{ position: "absolute", top: 440, display: "flex", flexDirection: "column", gap: 22 }}>
        {ADD.map(([code, name], i) => {
          const hot = code === "E422";
          return (
            <AddChip key={code} code={code} name={name} lf={lf} at={4 + i * 5} hot={hot} focus={focus} />
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

const AddChip: React.FC<{ code: string; name: string; lf: number; at: number; hot: boolean; focus: number }> = ({ code, name, lf, at, hot, focus }) => {
  const s = useSp(lf, at);
  const dim = hot ? 1 : interpolate(focus, [0, 1], [1, 0.35]);
  const sc = hot ? 1 + 0.08 * focus : 1;
  return (
    <div style={{ display: "flex", alignItems: "center", gap: 26, width: 840, padding: "16px 26px", borderRadius: 20, background: hot && focus > 0 ? C.ink : "rgba(16,24,40,.82)", border: `4px solid ${hot && focus > 0 ? C.yellow : "rgba(255,255,255,.12)"}`, opacity: s * dim, transform: `translateX(${interpolate(s, [0, 1], [-140, 0])}px) scale(${sc})` }}>
      <div style={{ fontFamily: TITLE, fontSize: 70, color: hot ? C.yellow : "#9fe05a", width: 200 }}>{code}</div>
      <div style={{ fontFamily: BODY, fontWeight: 700, fontSize: 46, color: C.white }}>{name}</div>
    </div>
  );
};

const NS = [
  ["A", "#038141"],
  ["B", "#85BB2F"],
  ["C", "#FECB02"],
  ["D", "#EE8100"],
  ["E", "#E63E11"],
];

const S8: React.FC<P> = ({ lf, dur }) => {
  const a = useSp(lf, 0);
  const pick = useSp(lf, 38, 300, 9);
  const nova = useSp(lf, Math.round(dur * 0.59), 300, 10);
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ position: "absolute", top: 290, fontFamily: TITLE, fontSize: 90, color: C.white, opacity: a }}>NUTRI-SCORE</div>
      <div style={{ position: "absolute", top: 480, display: "flex", alignItems: "center", gap: 10 }}>
        {NS.map(([l, col]) => {
          const isE = l === "E";
          const s = isE ? interpolate(pick, [0, 1], [1, 1.35]) : 1;
          return (
            <div key={l} style={{ width: 130, height: 160, background: col, borderRadius: 20, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: TITLE, fontSize: 110, color: C.white, opacity: isE ? 1 : interpolate(pick, [0, 1], [1, 0.35]), transform: `scale(${s})`, zIndex: isE ? 2 : 1, boxShadow: isE ? "0 0 0 8px #fff" : "none", marginLeft: isE ? 40 : 0 }}>{l}</div>
          );
        })}
      </div>
      <div style={{ position: "absolute", top: 740, fontFamily: TITLE, fontSize: 72, color: C.red, opacity: pick }}>LA PIRE NOTE</div>
      <div style={{ position: "absolute", top: 880, opacity: nova, transform: `scale(${interpolate(nova, [0, 1], [1.8, 1])}) rotate(-3deg)` }}>
        <div style={{ background: C.red, color: C.white, fontFamily: TITLE, fontSize: 62, padding: "14px 36px", borderRadius: 18 }}>NOVA 4 · ULTRA-TRANSFORMÉ</div>
      </div>
    </AbsoluteFill>
  );
};

const Check: React.FC<{ ok: boolean }> = ({ ok }) => (
  <div style={{ width: 90, height: 90, borderRadius: "50%", background: ok ? C.green : C.yellow, display: "flex", alignItems: "center", justifyContent: "center", flexShrink: 0 }}>
    <svg width={52} height={52} viewBox="0 0 24 24">
      {ok ? <path d="M4 12.5l5 5L20 6.5" fill="none" stroke="#ffffff" strokeWidth={3.4} strokeLinecap="round" strokeLinejoin="round" /> : <path d="M12 5v14M5 12h14" stroke="#111" strokeWidth={3.4} strokeLinecap="round" />}
    </svg>
  </div>
);

const S9: React.FC<P> = ({ lf, dur }) => {
  const a = useSp(lf, 0);
  const no = useSp(lf, Math.round(dur * 0.16), 320, 9);
  const l1 = useSp(lf, Math.round(dur * 0.23));
  const l2 = useSp(lf, Math.round(dur * 0.48));
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ position: "absolute", top: 280, textAlign: "center", opacity: a }}>
        <div style={{ fontFamily: TITLE, fontSize: 84, color: C.white }}>ON INTERDIT TOUT ?</div>
        <div style={{ fontFamily: TITLE, fontSize: 200, color: C.green, lineHeight: 1, transform: `scale(${interpolate(no, [0, 1], [0.3, 1])})` }}>NON.</div>
      </div>
      <div style={{ position: "absolute", top: 640, display: "flex", flexDirection: "column", gap: 40, width: 880 }}>
        <div style={{ display: "flex", alignItems: "center", gap: 28, opacity: l1, transform: `translateX(${interpolate(l1, [0, 1], [100, 0])}px)` }}>
          <Check ok />
          <div style={{ fontFamily: TITLE, fontSize: 62, color: C.white, lineHeight: 1.05 }}>DE TEMPS EN TEMPS :<br /><span style={{ color: C.green }}>PAS UN DRAME</span></div>
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 28, opacity: l2, transform: `translateX(${interpolate(l2, [0, 1], [100, 0])}px)` }}>
          <Check ok={false} />
          <div style={{ fontFamily: TITLE, fontSize: 62, color: C.white, lineHeight: 1.05 }}>AU QUOTIDIEN :<br /><span style={{ color: C.ink }}>GÂTEAU AU YAOURT MAISON, MOINS SUCRÉ</span></div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

const S10: React.FC<P> = ({ lf }) => {
  const a = useSp(lf, 0, 260, 11);
  const b = useSp(lf, 12);
  const pulse = 1 + 0.05 * Math.sin(lf / 4);
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ position: "absolute", top: 360, transform: `scale(${interpolate(a, [0, 1], [0.6, 1])})` }}>
        <Wordmark scale={2.3} />
      </div>
      <div style={{ position: "absolute", top: 600, fontFamily: TITLE, fontSize: 74, color: C.white, textAlign: "center", lineHeight: 1.1, opacity: b }}>ON DÉCRYPTE<br />TON CADDIE</div>
      <div style={{ position: "absolute", top: 860, transform: `scale(${pulse * interpolate(b, [0, 1], [0.5, 1])})` }}>
        <div style={{ background: C.red, color: C.white, fontFamily: TITLE, fontSize: 96, padding: "20px 70px", borderRadius: 60, boxShadow: "0 12px 40px rgba(230,57,70,.45)" }}>ABONNE-TOI</div>
      </div>
    </AbsoluteFill>
  );
};

const S11: React.FC<P> = ({ lf, yt }) => {
  const a = useSp(lf, 0, 260, 11);
  const b = useSp(lf, 10);
  const bounce = Math.abs(Math.sin(lf / 7)) * 26;
  return (
    <AbsoluteFill style={{ alignItems: "center" }}>
      <div style={{ position: "absolute", top: 300, textAlign: "center", opacity: a, transform: `scale(${interpolate(a, [0, 1], [0.8, 1])})` }}>
        <div style={{ fontFamily: TITLE, fontSize: 84, color: C.white, lineHeight: 1.05 }}>DÉCRYPTE N'IMPORTE<br />QUELLE ÉTIQUETTE</div>
        <div style={{ marginTop: 26 }}><Pill bg={C.yellow} size={64}>C'EST GRATUIT</Pill></div>
      </div>
      <div style={{ position: "absolute", top: yt ? 860 : 760, display: "flex", flexDirection: "column", alignItems: "center", opacity: b }}>
        {!yt && (
          <svg width={120} height={150} viewBox="0 0 60 75" style={{ transform: `translateY(${-bounce}px)` }}>
            <path d="M30 4 L56 34 H40 V72 H20 V34 H4 Z" fill={C.green} />
          </svg>
        )}
        <div style={{ marginTop: 20, background: C.green, color: C.white, fontFamily: TITLE, fontSize: yt ? 76 : 92, padding: yt ? "18px 44px" : "18px 60px", borderRadius: 60, transform: `scale(${1 + 0.04 * Math.sin(lf / 4)})` }}>
          {yt ? "LIEN EN COMMENTAIRE" : "LIEN EN BIO"}
        </div>
        {yt && <div style={{ marginTop: 18, fontFamily: TITLE, fontSize: 56, color: C.white }}>ÉPINGLÉ ↓</div>}
      </div>
    </AbsoluteFill>
  );
};

const SCENES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11];

// ---------- frame ----------
const Caption: React.FC<{ yt: boolean }> = ({ yt }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const caps: [number, string][] = [...CAPS, [CTA_AT + 4.05, yt ? LAST_YT : LAST_BIO]];
  let idx = 0;
  for (let i = 0; i < caps.length; i++) if (frame >= Math.round(caps[i][0] * fps)) idx = i;
  const start = Math.round(caps[idx][0] * fps);
  const txt = caps[idx][1];
  const pop = spring({ frame: frame - start, fps, config: { stiffness: 320, damping: 16 } });
  return (
    <div style={{ position: "absolute", left: 90, right: 130, top: 1290, height: 250, display: "flex", alignItems: "center", justifyContent: "center" }}>
      <div style={{ fontFamily: BOLD, fontSize: txt.length > 70 ? 44 : 52, lineHeight: 1.18, color: C.white, textAlign: "center", background: "rgba(16,24,40,.88)", padding: "14px 24px", borderRadius: 18, transform: `scale(${interpolate(pop, [0, 1], [0.92, 1])})` }}>
        {txt}
      </div>
    </div>
  );
};

export const Short: React.FC<{ starts: number[]; showSafe: boolean; yt: boolean }> = ({ starts, showSafe, yt }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const st = (starts && starts.length === 11 ? starts : DEFAULT_STARTS).map((s) => Math.round(s * fps));
  let seg = 0;
  for (let i = 0; i < st.length; i++) if (frame >= st[i]) seg = i;
  const segStart = st[seg];
  const segEnd = seg + 1 < st.length ? st[seg + 1] : durationInFrames;
  const lf = frame - segStart;
  const dur = segEnd - segStart;
  const Scene = SCENES[seg];
  const punch = spring({ frame: lf, fps, config: { stiffness: 260, damping: 18 } });
  const scale = interpolate(punch, [0, 1], [1.07, 1]);
  const flash = interpolate(lf, [0, 3], [0.35, 0], clamp);
  const glowY = 40 + 10 * Math.sin(frame / 50);

  return (
    <AbsoluteFill style={{ background: C.bg }}>
      <AbsoluteFill style={{ background: `radial-gradient(circle at 50% ${glowY}%, rgba(255,255,255,.22), rgba(255,255,255,0) 60%)` }} />
      <AbsoluteFill style={{ transform: `scale(${scale})` }}>
        <Scene lf={lf} dur={dur} yt={yt} />
      </AbsoluteFill>
      {seg !== 9 && (
        <div style={{ position: "absolute", top: 150, left: 90 }}>
          <Wordmark scale={0.9} />
        </div>
      )}
      <Caption yt={yt} />
      <Audio src={staticFile("voice.mp3")} />
      <Sequence from={Math.round(CTA_AT * fps)}>
        <Audio src={staticFile(yt ? "cta_yt.mp3" : "cta_bio.mp3")} />
      </Sequence>
      <div style={{ position: "absolute", top: 1552, left: 90, right: 130, textAlign: "center", fontFamily: BODY, fontSize: 26, color: C.grey }}>
        Source : Open Food Facts, Kinder Délice 4 × 39 g (code 8000500411537)
      </div>
      <div style={{ position: "absolute", top: 0, left: 0, height: 10, width: `${(frame / durationInFrames) * 100}%`, background: C.green }} />
      <AbsoluteFill style={{ background: "#fff", opacity: seg === 0 ? 0 : flash }} />
      {showSafe && (
        <AbsoluteFill>
          <div style={{ position: "absolute", left: 90, top: 260, width: 900, height: 1400, outline: "3px dashed #39d" }} />
          <div style={{ position: "absolute", bottom: 0, left: 0, right: 0, height: 320, background: "rgba(255,0,0,.18)" }} />
          <div style={{ position: "absolute", top: 0, left: 0, right: 0, height: 120, background: "rgba(255,0,0,.18)" }} />
          <div style={{ position: "absolute", top: 120, bottom: 320, right: 0, width: 120, background: "rgba(255,128,0,.15)" }} />
        </AbsoluteFill>
      )}
    </AbsoluteFill>
  );
};
