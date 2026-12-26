interface ConfettiPiece {
  x: number;
  y: number;
  vx: number;
  vy: number;
  w: number;
  h: number;
  rot: number;
  vrot: number;
  color: string;
  alpha: number;
  gravity: number;
  swayPhase: number;
  swayAmp: number;
  persistent: boolean;
}

const COLORS = [
  '#FD0B03', // vermilion
  '#a855f7', // purple
  '#c084fc', // lavender
  '#FBBF24', // gold
  '#0578ff', // tile blue
  '#6ee750', // tile green
  '#ff4d8b', // tile pink
  '#ff6200', // tile orange
  '#FFFFFF'  // crisp white
];

export function mountEndedConfetti(panel: HTMLElement): () => void {
  const canvas = document.createElement('canvas');
  canvas.className = 'ended-confetti-canvas';
  canvas.setAttribute('aria-hidden', 'true');
  panel.insertBefore(canvas, panel.firstChild);

  const ctx = canvas.getContext('2d');
  if (!ctx) {
    canvas.remove();
    return () => {};
  }

  let width = 0;
  let height = 0;
  let dpr = 1;
  let rafId: number | null = null;
  let destroyed = false;
  let burstTimer = 0.25;
  const pieces: ConfettiPiece[] = [];

  function syncSize() {
    width = panel.clientWidth || 320;
    height = panel.clientHeight || 320;
    dpr = Math.min(2, window.devicePixelRatio || 1);
    canvas.width = Math.max(1, Math.round(width * dpr));
    canvas.height = Math.max(1, Math.round(height * dpr));
    ctx!.setTransform(dpr, 0, 0, dpr, 0, 0);
  }

  function makeShowerPiece(randomY = false): ConfettiPiece {
    const isStrip = Math.random() < 0.55;
    return {
      x: Math.random() * width,
      y: randomY ? Math.random() * height : -10 - Math.random() * 40,
      vx: (Math.random() - 0.5) * 18,
      vy: 38 + Math.random() * 44,
      w: isStrip ? 4 + Math.random() * 3 : 5 + Math.random() * 3,
      h: isStrip ? 9 + Math.random() * 5 : 5 + Math.random() * 3,
      rot: Math.random() * Math.PI * 2,
      vrot: (Math.random() - 0.5) * 5,
      color: COLORS[Math.floor(Math.random() * COLORS.length)],
      alpha: 0.72 + Math.random() * 0.28,
      gravity: 0,
      swayPhase: Math.random() * Math.PI * 2,
      swayAmp: 12 + Math.random() * 18,
      persistent: true
    };
  }

  function spawnPopperBurst() {
    const countPerSide = width < 500 ? 16 : 24;
    for (const side of [0, 1]) {
      const originX = side === 0 ? 10 : width - 10;
      const originY = height * 0.76;
      const dir = side === 0 ? 1 : -1;
      for (let i = 0; i < countPerSide; i++) {
        const angle = (Math.PI * 0.16) + Math.random() * (Math.PI * 0.28); // upward diagonal inward
        const speed = (width < 500 ? 220 : 310) + Math.random() * (width < 500 ? 160 : 240);
        const isStrip = Math.random() < 0.6;
        pieces.push({
          x: originX,
          y: originY,
          vx: Math.cos(angle) * speed * dir * (0.55 + Math.random() * 0.55),
          vy: -Math.sin(angle) * speed,
          w: isStrip ? 4 + Math.random() * 3 : 5 + Math.random() * 3,
          h: isStrip ? 10 + Math.random() * 4 : 5 + Math.random() * 3,
          rot: Math.random() * Math.PI * 2,
          vrot: (Math.random() - 0.5) * 10,
          color: COLORS[Math.floor(Math.random() * COLORS.length)],
          alpha: 0.95,
          gravity: 420 + Math.random() * 140,
          swayPhase: Math.random() * Math.PI * 2,
          swayAmp: 16,
          persistent: false
        });
      }
    }
  }

  syncSize();
  const showerCount = width < 500 ? 18 : 28;
  for (let i = 0; i < showerCount; i++) {
    pieces.push(makeShowerPiece(true));
  }

  const ro =
    typeof ResizeObserver !== 'undefined'
      ? new ResizeObserver(() => {
          syncSize();
        })
      : null;
  ro?.observe(panel);

  let last = performance.now();
  function step(now: number) {
    if (destroyed) return;
    const dt = Math.min(0.033, Math.max(0, (now - last) / 1000));
    last = now;

    burstTimer -= dt;
    if (burstTimer <= 0) {
      spawnPopperBurst();
      burstTimer = 6.5;
    }

    ctx!.clearRect(0, 0, width, height);

    for (let i = pieces.length - 1; i >= 0; i--) {
      const p = pieces[i];
      p.swayPhase += dt * 3.0;
      if (p.persistent) {
        p.x += (p.vx + Math.sin(p.swayPhase) * p.swayAmp) * dt;
        p.y += p.vy * dt;
        p.rot += p.vrot * dt;
        if (p.y > height + 14) {
          p.y = -10;
          p.x = Math.random() * width;
        }
        if (p.x < -12) p.x = width + 8;
        if (p.x > width + 12) p.x = -8;
      } else {
        p.vy += p.gravity * dt;
        p.vx *= Math.pow(0.45, dt);
        p.x += (p.vx + Math.sin(p.swayPhase) * p.swayAmp) * dt;
        p.y += p.vy * dt;
        p.rot += p.vrot * dt;
        if (p.y > height - 60) {
          p.alpha = Math.max(0, p.alpha - dt * 2.2);
        }
        if (p.y > height + 16 || p.alpha <= 0.02) {
          pieces.splice(i, 1);
          continue;
        }
      }

      ctx!.save();
      ctx!.globalAlpha = p.alpha;
      ctx!.translate(p.x, p.y);
      ctx!.rotate(p.rot);
      ctx!.fillStyle = p.color;
      // Sharp 0px brutalist confetti rectangles with gentle 2D tumble
      const scaleY = 0.45 + Math.abs(Math.cos(p.swayPhase * 1.4)) * 0.55;
      ctx!.fillRect(-p.w * 0.5, (-p.h * scaleY) * 0.5, p.w, p.h * scaleY);
      ctx!.restore();
    }

    rafId = requestAnimationFrame(step);
  }

  rafId = requestAnimationFrame(step);

  return () => {
    destroyed = true;
    if (rafId !== null) cancelAnimationFrame(rafId);
    ro?.disconnect();
    canvas.remove();
  };
}
