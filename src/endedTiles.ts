export interface EndedTilesHandle {
  destroy: () => void;
}

interface TileDef {
  name: string;
  isRainbow?: boolean;
  rotateOnAction: boolean;
  svg: string;
}

interface TileState {
  idx: number;
  name: string;
  isRainbow: boolean;
  el: HTMLButtonElement;
  svgEl: SVGElement;
  shadowEl: HTMLDivElement;
  x: number;
  y: number;
  vx: number;
  vy: number;
  g: number;
  surface: 0 | 1; // 0 = panel bottom floor, 1 = top edge of THANK YOU, PUNE.
  droppingToFloor: boolean;
  platformCooldown: number;
  coinBumpActive: boolean;
  savedVx: number;
  coinHitFired: boolean;
  airborne: boolean;
  alpha: number;
  rot: number;
  introRotStart: number;
  introDelay: number;
  introActive: boolean;
  introSettled: boolean;
  introBouncesLeft: number;
  spinStart: number;
  spinTarget: number;
  airTime: number;
  expectedAirTime: number;
  rotateOnAction: boolean;
  sx: number;
  sy: number;
  origin: string;
  squashTime: number;
  squashElapsed: number;
  crouchTimer: number;
  pendingLeap: {
    vy: number;
    g: number;
    spinDir: number;
    peakHeight: number;
    targetSurface: 0 | 1;
  } | null;
  cooldown: number;
  bouncesLeft: number;
  tx: number;
  ty: number;
  startX: number;
  startY: number;
  startRot: number;
  targetRot: number;
}

type StageMode = 'intro' | 'free' | 'gather' | 'crown' | 'hold' | 'scatter';

function clamp(v: number, lo: number, hi: number): number {
  return v < lo ? lo : v > hi ? hi : v;
}

function easeOutCubic(p: number): number {
  return 1 - Math.pow(1 - p, 3);
}

function easeInOutCubic(p: number): number {
  return p < 0.5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
}

export function mountEndedTiles(
  panel: HTMLElement,
  track: HTMLElement,
  headlineEl: HTMLElement | null,
  cloudEl: HTMLElement | null = null
): EndedTilesHandle {
  const checkerboardColors: string[][] = [
    ['#a6360d', '#6ee750', '#013357', '#b052ff', '#8f0a3e'],
    ['#ff6200', '#3b4400', '#0578ff', '#580e98', '#ff4d8b'],
    ['#a6360d', '#6ee750', '#013357', '#b052ff', '#8f0a3e'],
    ['#ff6200', '#3b4400', '#0578ff', '#580e98', '#ff4d8b'],
    ['#a6360d', '#6ee750', '#013357', '#b052ff', '#8f0a3e']
  ];

  let cbRects = '';
  for (let r = 0; r < 5; r++) {
    for (let c = 0; c < 5; c++) {
      cbRects += `<rect x="${c * 20}" y="${r * 20}" width="20" height="20" fill="${checkerboardColors[r][c]}"/>`;
    }
  }

  const tileDefs: TileDef[] = [
    {
      name: 'blue-cross',
      rotateOnAction: true,
      svg: '<svg viewBox="0 0 100 100"><rect width="100" height="100" fill="#0578ff"/><g fill="#000"><circle cx="28" cy="28" r="19"/><circle cx="72" cy="28" r="19"/><circle cx="28" cy="72" r="19"/><circle cx="72" cy="72" r="19"/><rect x="24" y="24" width="52" height="52" rx="14"/></g><circle cx="50" cy="50" r="14" fill="#0578ff"/></svg>'
    },
    {
      name: 'green-trio',
      rotateOnAction: false,
      svg: '<svg viewBox="0 0 100 100"><rect width="100" height="100" fill="#6ee750"/><g fill="#000"><circle cx="50" cy="31" r="17"/><circle cx="31" cy="67" r="17"/><circle cx="69" cy="67" r="17"/></g></svg>'
    },
    {
      name: 'pink-dot',
      rotateOnAction: false,
      svg: '<svg viewBox="0 0 100 100"><rect width="100" height="100" fill="#ff4d8b"/><circle cx="50" cy="50" r="26" fill="#000"/></svg>'
    },
    {
      name: 'pixel-grid',
      isRainbow: true,
      rotateOnAction: true,
      svg: `<svg viewBox="0 0 100 100" shape-rendering="crispEdges">${cbRects}</svg>`
    },
    {
      name: 'orange-arc',
      rotateOnAction: true,
      svg: '<svg viewBox="0 0 100 100"><rect width="100" height="100" fill="#ff6200"/><path d="M28 76 A48 48 0 0 1 76 28" fill="none" stroke="#000" stroke-width="18" stroke-linecap="butt"/></svg>'
    },
    {
      name: 'violet-dumbbell',
      rotateOnAction: true,
      svg: '<svg viewBox="0 0 100 100"><rect width="100" height="100" fill="#b052ff"/><g fill="#000" transform="rotate(45 50 50)"><circle cx="24" cy="50" r="18"/><circle cx="76" cy="50" r="18"/><rect x="24" y="39" width="52" height="22"/></g></svg>'
    }
  ];

  const tiles: TileState[] = [];
  let rainbowTile: TileState | null = null;
  let rafId: number | null = null;
  let destroyed = false;

  const bubbleEl = document.createElement('div');
  bubbleEl.className = 'tile-bubble mono';
  bubbleEl.setAttribute('aria-hidden', 'true');
  bubbleEl.textContent = 'Thank you!';
  track.appendChild(bubbleEl);
  let bubbleVisible = false;

  let trackWidth = track.clientWidth || 320;
  let isDesktop = window.innerWidth >= 1024;
  let hasLedge = window.innerWidth >= 640 && Boolean(headlineEl);
  let tileSize = isDesktop ? 28 : 22;
  let cornerPad = Math.ceil(tileSize * 0.21) + 1;
  let MIN_SPEED = isDesktop ? 56 : 38;
  let MAX_CRUISE = isDesktop ? 102 : 66;
  let JUMP_LEAD = isDesktop ? 44 : 32;
  let LEAP_CLEAR = isDesktop ? 14 : 8;
  let DEFAULT_G = isDesktop ? 980 : 860;
  const JUMP_PROB = 0.50;
  let lastPairChoice: Record<string, number> = {};

  // Measured upper ledge (top cap edge of THANK YOU, PUNE. relative to track bottom)
  let ledgeLeft = 0;
  let ledgeRight = 0;
  let ledgeY = 0; // negative px upward from track bottom

  let mode: StageMode = 'intro';
  let introStarted = false;
  let introTimer = 0;
  let modeTimer = 0;
  let nextStackIn = 6.5;
  const STACK_INTERVAL = 18;
  let stackSlots: { base?: TileState[]; mid?: TileState[] } = {};
  let stackSide = 1;

  // Measured visible cloud body bounds (excluding empty SVG padding) relative to track
  let hasCloud = false;
  let cloudLeftX = 0;
  let cloudRightX = 0;
  let cloudCenterX = 0;
  let cloudBottomY = -999;
  let cloudTopY = -999;

  interface ActiveCoin {
    el: HTMLDivElement;
    x: number;
    startY: number;
    elapsed: number;
    dur: number;
  }
  const activeCoins: ActiveCoin[] = [];
  let cloudBumpTimer: number | null = null;
  let nextCoinIn = 3.8 + Math.random() * 2.5; // First random coin-bump fires soon, then every 8-14s

  const COIN_SVG =
    '<svg viewBox="0 0 9 11" shape-rendering="crispEdges" aria-hidden="true">' +
    '<rect x="2" y="0" width="5" height="1" fill="#FF9900"/>' +
    '<rect x="1" y="1" width="1" height="1" fill="#FF9900"/>' +
    '<rect x="7" y="1" width="1" height="1" fill="#FF9900"/>' +
    '<rect x="0" y="2" width="1" height="7" fill="#FF9900"/>' +
    '<rect x="8" y="2" width="1" height="7" fill="#FF9900"/>' +
    '<rect x="1" y="9" width="1" height="1" fill="#FF9900"/>' +
    '<rect x="7" y="9" width="1" height="1" fill="#FF9900"/>' +
    '<rect x="2" y="10" width="5" height="1" fill="#B45309"/>' +
    '<rect x="2" y="1" width="5" height="9" fill="#FBBF24"/>' +
    '<rect x="1" y="2" width="7" height="7" fill="#FBBF24"/>' +
    '<rect x="2" y="2" width="1" height="4" fill="#FFFFFF"/>' +
    '<rect x="4" y="2" width="1" height="7" fill="#D97706"/>' +
    '<rect x="3" y="3" width="1" height="5" fill="#FEF08A"/>' +
    '</svg>';

  function triggerCloudCoin() {
    if (cloudEl) {
      cloudEl.classList.remove('is-bumped');
      void cloudEl.offsetWidth;
      cloudEl.classList.add('is-bumped');
      if (cloudBumpTimer !== null) window.clearTimeout(cloudBumpTimer);
      cloudBumpTimer = window.setTimeout(() => {
        cloudEl.classList.remove('is-bumped');
        cloudBumpTimer = null;
      }, 160);
    }

    if (!hasCloud) measureLedge();
    if (!hasCloud) return;

    const el = document.createElement('div');
    el.className = 'mario-coin';
    el.setAttribute('aria-hidden', 'true');
    el.innerHTML = COIN_SVG;
    const coinX = cloudCenterX - 9;
    const coinStartY = cloudTopY - 2;
    el.style.left = '0';
    el.style.bottom = '0';
    el.style.transform = `translate3d(${coinX.toFixed(1)}px, ${coinStartY.toFixed(1)}px, 0) scaleX(1)`;
    el.style.opacity = '1';
    track.appendChild(el);
    activeCoins.push({ el, x: coinX, startY: coinStartY, elapsed: 0, dur: 0.72 });
  }

  function updateCoins(dt: number) {
    for (let i = activeCoins.length - 1; i >= 0; i--) {
      const c = activeCoins[i];
      c.elapsed += dt;
      const p = clamp(c.elapsed / c.dur, 0, 1);
      // Fast Mario upward pop, brief apex hang, soft rise before fade
      const rise = Math.sin(Math.min(1, p * 1.15) * (Math.PI * 0.5)) * 46;
      const y = c.startY - rise;
      const spin = Math.cos(p * Math.PI * 3.0);
      const sx = Math.abs(spin) < 0.16 ? (spin >= 0 ? 0.16 : -0.16) : spin;
      const opacity = p < 0.65 ? 1 : clamp(1 - (p - 0.65) / 0.35, 0, 1);
      c.el.style.transform = `translate3d(${c.x.toFixed(1)}px, ${y.toFixed(1)}px, 0) scaleX(${sx.toFixed(3)})`;
      c.el.style.opacity = opacity.toFixed(3);
      if (p >= 1) {
        c.el.remove();
        activeCoins.splice(i, 1);
      }
    }
  }

  function measureLedge() {
    hasLedge = window.innerWidth >= 640 && Boolean(headlineEl);
    if (!hasLedge || !headlineEl) {
      ledgeLeft = 0;
      ledgeRight = 0;
      ledgeY = 0;
      hasCloud = false;
      return;
    }
    const trackRect = track.getBoundingClientRect();
    const headRect = headlineEl.getBoundingClientRect();
    if (trackRect.width <= 0 || headRect.width <= 0 || headRect.height <= 0) return;

    ledgeLeft = clamp(headRect.left - trackRect.left + 4, 0, Math.max(0, trackWidth - tileSize));
    ledgeRight = clamp(headRect.right - trackRect.left - 4, ledgeLeft + tileSize * 2, trackWidth);
    // Offset slightly down (~8px) so tiles stand flush on the flat cap tops of Roboto Flex uppercase letters
    const capTop = headRect.top + 8;
    ledgeY = Math.min(-40, capTop - trackRect.bottom);

    const cloudSvg = cloudEl?.querySelector('svg') ?? cloudEl;
    if (cloudSvg) {
      const cRect = cloudSvg.getBoundingClientRect();
      if (cRect.width > 0 && cRect.height > 0) {
        hasCloud = true;
        // Visible cloud body in viewBox="0 0 28 20" spans x=4..23, y=5..17
        cloudLeftX = cRect.left + cRect.width * (4 / 28) - trackRect.left;
        cloudRightX = cRect.left + cRect.width * (23 / 28) - trackRect.left;
        cloudCenterX = cRect.left + cRect.width * 0.5 - trackRect.left;
        cloudBottomY = cRect.top + cRect.height * (17 / 20) - trackRect.bottom;
        cloudTopY = cRect.top + cRect.height * (5 / 20) - trackRect.bottom;
      } else {
        hasCloud = false;
      }
    } else {
      hasCloud = false;
    }
  }

  function isUnderCloud(x: number, widthPad = 0): boolean {
    if (!hasCloud) return false;
    return x + tileSize + widthPad > cloudLeftX && x - widthPad < cloudRightX;
  }

  function launchCoinBump(tile: TileState): boolean {
    if (!hasCloud || !hasLedge || tile.surface !== 1 || tile.airborne || tile.pendingLeap) return false;
    const travelDist = tile.y - (cloudBottomY + tileSize);
    if (travelDist <= 4) return false;
    tile.coinBumpActive = true;
    tile.coinHitFired = false;
    tile.savedVx = tile.vx || (Math.random() < 0.5 ? MIN_SPEED : -MIN_SPEED);
    tile.vx = 0; // Jump straight up so it never clips sideways into another tile or cloud
    tile.bouncesLeft = 0;
    tile.rot = Math.round(tile.rot / 90) * 90;
    tile.spinStart = tile.rot;
    tile.spinTarget = tile.rot;
    tile.airborne = true;
    tile.surface = 1;
    tile.droppingToFloor = false;
    tile.g = DEFAULT_G;
    // Exact velocity so apex kisses cloudBottomY cleanly (zero overlap)
    tile.vy = -Math.sqrt(2 * DEFAULT_G * (travelDist + 4));
    tile.airTime = 0;
    tile.expectedAirTime = Math.max(0.24, (2 * Math.abs(tile.vy)) / DEFAULT_G);
    tile.platformCooldown = 3.6 + Math.random() * 2.2;
    triggerSquash(tile, 0.9, 1.12, 'center bottom', 0.14);
    return true;
  }

  function updateMetrics() {
    const prevMax = Math.max(1, trackWidth - tileSize);
    trackWidth = track.clientWidth || 320;
    isDesktop = window.innerWidth >= 1024;
    tileSize = isDesktop ? 28 : 22;
    cornerPad = Math.ceil(tileSize * 0.21) + 1;
    MIN_SPEED = isDesktop ? 56 : 38;
    MAX_CRUISE = isDesktop ? 102 : 66;
    JUMP_LEAD = isDesktop ? 44 : 32;
    LEAP_CLEAR = isDesktop ? 14 : 8;
    DEFAULT_G = isDesktop ? 980 : 860;
    measureLedge();

    const newMax = Math.max(0, trackWidth - tileSize);
    if (mode === 'free' || mode === 'intro') {
      if (mode === 'intro' && !introStarted && tiles.length > 0) {
        const evenSpacing = Math.max(tileSize * tiles.length, newMax) / tiles.length;
        for (let i = 0; i < tiles.length; i++) {
          tiles[i].x = clamp(i * evenSpacing + 4, 0, newMax);
        }
      } else {
        const ratio = newMax / prevMax;
        for (const t of tiles) {
          t.x = clamp(t.x * ratio, 0, newMax);
          if (!hasLedge && t.surface === 1) {
            t.surface = 0;
            t.airborne = true;
            t.droppingToFloor = true;
          }
        }
      }
      if (mode === 'free') {
        separateGrounded(newMax, 0);
        if (hasLedge) separateGrounded(Math.max(ledgeLeft, ledgeRight - tileSize), 1);
      }
    } else {
      assignStackTargets();
    }
  }

  function surfaceFloorY(surface: 0 | 1): number {
    return surface === 1 && hasLedge ? ledgeY : 0;
  }

  function surfaceBounds(surface: 0 | 1): [number, number] {
    if (surface === 1 && hasLedge) {
      return [ledgeLeft, Math.max(ledgeLeft, ledgeRight - tileSize)];
    }
    return [0, Math.max(0, trackWidth - tileSize)];
  }

  function hasAdjacentGrounded(tile: TileState, side: -1 | 1): boolean {
    for (const o of tiles) {
      if (o === tile || o.airborne || o.surface !== tile.surface) continue;
      if (side < 0 && o.x < tile.x && tile.x - (o.x + tileSize) < 4) return true;
      if (side > 0 && o.x > tile.x && o.x - (tile.x + tileSize) < 4) return true;
    }
    return false;
  }

  function triggerSquash(tile: TileState, sx: number, sy: number, origin: string, dur?: number) {
    const [minPos, maxPos] = surfaceBounds(tile.surface);
    if (sx > 1) {
      const nearL = tile.x < minPos + 4 || hasAdjacentGrounded(tile, -1);
      const nearR = tile.x > maxPos - 4 || hasAdjacentGrounded(tile, 1);
      if (nearL && nearR) {
        sx = 1;
      } else if (nearL) {
        origin = 'left bottom';
        sx = Math.min(sx, 1.04);
      } else if (nearR) {
        origin = 'right bottom';
        sx = Math.min(sx, 1.04);
      }
    }
    tile.sx = sx;
    tile.sy = sy;
    tile.origin = origin;
    tile.el.style.transformOrigin = origin;
    tile.squashTime = dur || 0.14;
    tile.squashElapsed = 0;
  }

  function startLeap(
    tile: TileState,
    peakHeight: number,
    gravity: number,
    spinDir: number,
    anticipation: number,
    targetSurface?: 0 | 1
  ) {
    const [minPos, maxPos] = surfaceBounds(tile.surface);
    const nearWall = tile.x < minPos + cornerPad + 2 || tile.x > maxPos - cornerPad - 2;
    const dest = targetSurface ?? tile.surface;
    tile.crouchTimer = anticipation || 0;
    tile.pendingLeap = {
      vy: -Math.sqrt(2 * gravity * peakHeight),
      g: gravity,
      spinDir: nearWall ? 0 : spinDir,
      peakHeight,
      targetSurface: dest
    };
    if (tile.crouchTimer > 0) {
      triggerSquash(tile, 1.0, 0.86, 'center bottom', tile.crouchTimer + 0.04);
    } else {
      executePendingLeap(tile);
    }
  }

  function executePendingLeap(tile: TileState) {
    const p = tile.pendingLeap;
    if (!p) return;
    tile.pendingLeap = null;
    tile.surface = p.targetSurface;
    tile.droppingToFloor = p.targetSurface === 0;
    tile.vy = p.vy;
    tile.g = p.g;
    tile.y -= 0.5;
    tile.airborne = true;
    tile.spinStart = tile.rot;
    tile.spinTarget =
      tile.rotateOnAction && p.spinDir !== 0 ? tile.rot + (p.spinDir > 0 ? 90 : -90) : tile.rot;
    tile.airTime = 0;
    tile.expectedAirTime = Math.max(0.24, (2 * Math.abs(p.vy)) / p.g);
    triggerSquash(tile, 0.9, 1.12, 'center bottom', 0.18);
  }

  function separateGrounded(maxPos: number, surface: 0 | 1) {
    const minPos = surface === 1 && hasLedge ? ledgeLeft : 0;
    const floorY = surfaceFloorY(surface);
    const grounded = tiles.filter((t) => !t.airborne && t.surface === surface && Math.abs(t.y - floorY) < 1.5);
    if (!grounded.length) return;
    grounded.sort((a, b) => a.x - b.x);
    if (grounded[0].x < minPos) grounded[0].x = minPos;
    for (let j = 1; j < grounded.length; j++) {
      const minX = grounded[j - 1].x + tileSize;
      if (grounded[j].x < minX) grounded[j].x = minX;
    }
    const lastIdx = grounded.length - 1;
    if (grounded[lastIdx].x > maxPos) grounded[lastIdx].x = maxPos;
    for (let k = lastIdx - 1; k >= 0; k--) {
      const maxX = grounded[k + 1].x - tileSize;
      if (grounded[k].x > maxX) grounded[k].x = maxX;
    }
    if (grounded[0].x < minPos) grounded[0].x = minPos;
  }

  function separateAirborne(maxPos: number) {
    for (let i = 0; i < tiles.length; i++) {
      for (let j = i + 1; j < tiles.length; j++) {
        const a = tiles[i];
        const b = tiles[j];
        if (!a.airborne && !b.airborne) continue;
        const dx = b.x - a.x;
        const dy = b.y - a.y;
        const minSep = tileSize + 3;
        if (Math.abs(dx) < minSep && Math.abs(dy) < minSep) {
          const overlapX = minSep - Math.abs(dx);
          const overlapY = minSep - Math.abs(dy);
          if (overlapX <= overlapY) {
            const pushDir = dx >= 0 ? 1 : -1;
            if (a.airborne && b.airborne) {
              a.x = clamp(a.x - pushDir * overlapX * 0.5, 0, maxPos);
              b.x = clamp(b.x + pushDir * overlapX * 0.5, 0, maxPos);
              const tmpV = a.vx;
              a.vx = b.vx;
              b.vx = tmpV;
            } else if (a.airborne) {
              a.x = clamp(a.x - pushDir * overlapX, 0, maxPos);
              a.vx = -pushDir * Math.max(MIN_SPEED, Math.abs(a.vx));
            } else {
              b.x = clamp(b.x + pushDir * overlapX, 0, maxPos);
              b.vx = pushDir * Math.max(MIN_SPEED, Math.abs(b.vx));
            }
          } else {
            const upper = a.y < b.y ? a : b;
            upper.y = Math.min(upper.y, (upper === a ? b.y : a.y) - minSep);
            if (upper.vy > 0) upper.vy = -Math.max(120, upper.vy * 0.45);
          }
        }
      }
    }
  }

  function getPyramidCoords() {
    const S = tileSize;
    const cx = trackWidth * 0.5;
    const baseL = cx - S * 1.5;
    const baseC = cx - S * 0.5;
    const baseR = cx + S * 0.5;
    const midL = cx - S;
    const midR = cx;
    const topX = cx - S * 0.5;
    const parkRight = Math.min(trackWidth - S - 6, baseR + S * 2.2);
    const parkLeft = Math.max(6, baseL - S * 2.2);
    return {
      base: [
        { x: baseL, y: 0 },
        { x: baseC, y: 0 },
        { x: baseR, y: 0 }
      ],
      mid: [
        { x: midL, y: -S },
        { x: midR, y: -S }
      ],
      top: { x: topX, y: -S * 2 },
      parkX: stackSide > 0 ? parkRight : parkLeft
    };
  }

  function assignScatterTargets() {
    const S = tileSize;
    const pad = isDesktop ? 24 : 8;
    const maxPos = Math.max(0, trackWidth - S);
    const usable = Math.max(0, maxPos - pad * 2);
    const step = usable / 5;
    const baseArr = stackSlots.base || [];
    const midArr = stackSlots.mid || [];
    const slots = [pad, pad + step, pad + step * 2, pad + step * 3, pad + step * 4, pad + step * 5];
    if (midArr.length === 2 && baseArr.length === 3 && rainbowTile) {
      midArr[0].tx = slots[0];
      baseArr[0].tx = slots[1];
      if (stackSide > 0) {
        baseArr[1].tx = slots[2];
        rainbowTile.tx = slots[3];
      } else {
        rainbowTile.tx = slots[2];
        baseArr[1].tx = slots[3];
      }
      baseArr[2].tx = slots[4];
      midArr[1].tx = slots[5];
    }
  }

  function assignStackTargets() {
    const coords = getPyramidCoords();
    if (!stackSlots.base || !stackSlots.mid) return;
    for (let i = 0; i < stackSlots.base.length; i++) {
      stackSlots.base[i].tx = coords.base[i].x;
      stackSlots.base[i].ty = coords.base[i].y;
    }
    for (let j = 0; j < stackSlots.mid.length; j++) {
      stackSlots.mid[j].tx = coords.mid[j].x;
      stackSlots.mid[j].ty = coords.mid[j].y;
    }
    if (rainbowTile) {
      if (mode === 'gather') {
        rainbowTile.tx = coords.parkX;
        rainbowTile.ty = 0;
      } else if (mode === 'scatter') {
        assignScatterTargets();
      } else {
        rainbowTile.tx = coords.top.x;
        rainbowTile.ty = coords.top.y;
      }
    }
  }

  function startStackSequence() {
    if (!rainbowTile) return;
    mode = 'gather';
    modeTimer = 0;
    stackSide = rainbowTile.x >= trackWidth * 0.5 ? 1 : -1;

    const others: TileState[] = [];
    for (const t of tiles) {
      t.pendingLeap = null;
      t.crouchTimer = 0;
      t.coinBumpActive = false;
      t.coinHitFired = false;
      t.airborne = false;
      t.droppingToFloor = false;
      t.surface = 0;
      t.vy = 0;
      t.sx = 1;
      t.sy = 1;
      t.squashTime = 0;
      t.startX = t.x;
      t.startY = t.y;
      t.startRot = t.rot;
      t.targetRot = Math.round(t.rot / 90) * 90;
      if (!t.isRainbow) others.push(t);
    }

    others.sort((a, b) => a.x - b.x);
    stackSlots = {
      base: [others[0], others[2], others[4]],
      mid: [others[1], others[3]]
    };
    assignStackTargets();
  }

  function startScatter() {
    mode = 'scatter';
    modeTimer = 0;
    const spreadDir = stackSide > 0 ? -1 : 1;

    for (const t of tiles) {
      t.startX = t.x;
      t.startY = t.y;
      t.startRot = t.rot;
      t.targetRot = Math.round(t.rot / 90) * 90;
      t.sx = 1;
      t.sy = 1;
      t.squashTime = 0;
      t.airborne = false;
      t.surface = 0;
      t.droppingToFloor = false;
      t.vy = 0;
    }

    if (rainbowTile) {
      rainbowTile.targetRot = rainbowTile.startRot + spreadDir * 180;
    }
    assignScatterTargets();
  }

  function updateStack(dt: number) {
    modeTimer += dt;
    const coords = getPyramidCoords();
    const S = tileSize;
    const base = stackSlots.base;
    const mid = stackSlots.mid;
    if (!base || !mid || !rainbowTile) return;

    if (mode === 'gather') {
      const dur = 1.15;
      const p = clamp(modeTimer / dur, 0, 1);
      const e = easeInOutCubic(p);

      for (const bt of base) {
        bt.x = bt.startX + (bt.tx - bt.startX) * e;
        bt.y = bt.startY * (1 - e);
        bt.rot = bt.startRot + (bt.targetRot - bt.startRot) * e;
      }

      for (const mt of mid) {
        const mp = clamp((modeTimer - 0.14) / (dur - 0.14), 0, 1);
        const me = easeInOutCubic(mp);
        mt.x = mt.startX + (mt.tx - mt.startX) * me;
        mt.y = mt.startY * (1 - me) + -S * me - Math.sin(Math.PI * mp) * (isDesktop ? 22 : 16);
        mt.rot = mt.startRot + (mt.targetRot - mt.startRot) * me;
        mt.airborne = mp < 1;
      }

      const rb = rainbowTile;
      rb.x = rb.startX + (coords.parkX - rb.startX) * e;
      const crossCenter =
        Math.abs(rb.startX - coords.top.x) < S * 2.5 ||
        (rb.startX < coords.top.x && coords.parkX > coords.top.x) ||
        (rb.startX > coords.top.x && coords.parkX < coords.top.x);
      const parkArc = crossCenter
        ? Math.sin(Math.PI * p) * (S * 2.2)
        : Math.sin(Math.PI * p) * (isDesktop ? 16 : 12);
      rb.y = rb.startY * (1 - e) - parkArc;
      rb.rot = rb.startRot + (rb.targetRot - rb.startRot) * e;
      rb.airborne = p < 1;

      if (p >= 1) {
        for (const zt of tiles) {
          zt.rot = Math.round(zt.targetRot / 90) * 90;
          zt.airborne = false;
        }
        rb.startX = rb.x;
        rb.startY = 0;
        rb.startRot = rb.rot;
        rb.airborne = true;
        mode = 'crown';
        modeTimer = 0;
        triggerSquash(rb, 1.08, 0.88, 'center bottom', 0.12);
      }
      return;
    }

    if (mode === 'crown') {
      const cDur = 0.78;
      const crouchEnd = 0.12;
      const rb = rainbowTile;
      if (modeTimer <= crouchEnd) {
        rb.airborne = false;
        rb.y = 0;
        return;
      }
      const fp = clamp((modeTimer - crouchEnd) / (cDur - crouchEnd), 0, 1);
      const fe = easeOutCubic(fp);
      const peakExtra = isDesktop ? 22 : 16;
      rb.airborne = true;
      rb.x = rb.startX + (coords.top.x - rb.startX) * fp;
      rb.y = -2 * S * (fp * (2 - fp)) - Math.sin(Math.PI * fp) * peakExtra;
      const dir = coords.top.x >= rb.startX ? 1 : -1;
      rb.rot = rb.startRot + dir * 360 * fe;

      if (fp >= 1) {
        rb.x = coords.top.x;
        rb.y = coords.top.y;
        rb.rot = Math.round(rb.startRot / 90) * 90;
        rb.airborne = true;
        triggerSquash(rb, 1.08, 0.9, 'center bottom', 0.15);
        triggerSquash(mid[0], 1.0, 0.94, 'center bottom', 0.12);
        triggerSquash(mid[1], 1.0, 0.94, 'center bottom', 0.12);
        mode = 'hold';
        modeTimer = 0;
      }
      return;
    }

    if (mode === 'hold') {
      assignStackTargets();
      for (const bt of base) {
        bt.x = bt.tx;
        bt.y = 0;
      }
      for (const mt of mid) {
        mt.x = mt.tx;
        mt.y = -S;
      }
      rainbowTile.x = coords.top.x;
      const hopT = (modeTimer - 0.55) / 0.36;
      const crownHop = hopT > 0 && hopT < 1 ? Math.sin(Math.PI * hopT) * (isDesktop ? 10 : 7) : 0;
      rainbowTile.y = coords.top.y - crownHop;

      const showNow = modeTimer >= 0.14 && modeTimer < 2.25;
      if (showNow !== bubbleVisible) {
        bubbleVisible = showNow;
        bubbleEl.classList.toggle('is-visible', showNow);
      }
      bubbleEl.style.left = `${Math.round(coords.top.x + S + 10)}px`;
      bubbleEl.style.bottom = `${Math.round(S * 2 + crownHop + (S - 21) * 0.5)}px`;

      if (modeTimer >= 2.45) {
        if (bubbleVisible) {
          bubbleVisible = false;
          bubbleEl.classList.remove('is-visible');
        }
        startScatter();
      }
      return;
    }

    if (mode === 'scatter') {
      const sDur = 0.78;
      const sp = clamp(modeTimer / sDur, 0, 1);
      const se = easeOutCubic(sp);
      const maxPos = Math.max(0, trackWidth - S);

      for (const bs of base) {
        bs.x = clamp(bs.startX + (bs.tx - bs.startX) * se, 0, maxPos);
        bs.y = 0;
        bs.rot = bs.startRot + (bs.targetRot - bs.startRot) * se;
        bs.airborne = false;
      }

      for (const ms of mid) {
        const arcH = isDesktop ? 24 : 18;
        ms.x = clamp(ms.startX + (ms.tx - ms.startX) * se, 0, maxPos);
        ms.y = ms.startY * (1 - se) - Math.sin(Math.PI * sp) * arcH;
        ms.rot = ms.startRot + (ms.targetRot - ms.startRot) * se;
        ms.airborne = sp < 1;
      }

      const rbArc = isDesktop ? 14 : 10;
      rainbowTile.x = clamp(rainbowTile.startX + (rainbowTile.tx - rainbowTile.startX) * se, 0, maxPos);
      rainbowTile.y = rainbowTile.startY * (1 - sp * sp) - Math.sin(Math.PI * sp) * rbArc;
      rainbowTile.rot = rainbowTile.startRot + (rainbowTile.targetRot - rainbowTile.startRot) * se;
      rainbowTile.airborne = sp < 1;

      if (sp >= 1) {
        const resumeVs = isDesktop ? [76, -64, 88, -72, 62, -84] : [48, -40, 56, -46, 38, -52];
        tiles.forEach((rt, rIdx) => {
          rt.x = clamp(rt.tx, 0, maxPos);
          rt.y = 0;
          rt.vy = 0;
          rt.g = DEFAULT_G;
          rt.surface = 0;
          rt.droppingToFloor = false;
          rt.platformCooldown = 1.6 + Math.random() * 2.8;
          rt.airborne = false;
          rt.bouncesLeft = 1;
          rt.rot = Math.round(rt.targetRot / 90) * 90;
          rt.vx = resumeVs[rIdx % resumeVs.length];
          triggerSquash(rt, 1.05, 0.94, 'center bottom', 0.12);
        });
        separateGrounded(maxPos, 0);
        mode = 'free';
        modeTimer = 0;
        nextStackIn = STACK_INTERVAL;
        lastPairChoice = {};
      }
    }
  }

  function render() {
    for (const t of tiles) {
      t.el.style.opacity = t.alpha.toFixed(3);
      t.el.style.transform = `translate3d(${t.x.toFixed(2)}px,${t.y.toFixed(2)}px,0) scale(${t.sx.toFixed(3)},${t.sy.toFixed(3)})`;
      const zBase = t.isRainbow && mode !== 'free' ? 30 : t.surface === 1 ? 18 : 10;
      t.el.style.zIndex = String(t.airborne || t.y < -1 ? zBase + Math.min(20, Math.round(-t.y * 0.2)) : 12);
      t.svgEl.style.transform = `rotate(${t.rot.toFixed(2)}deg)`;

      // Contact shadow directly beneath the tile on whichever platform it sits above
      const localFloorY = surfaceFloorY(t.surface);
      const lift = Math.max(0, localFloorY - t.y);
      const showShadow =
        mode === 'free'
          ? lift > 0.5
          : mode === 'intro'
            ? t.alpha > 0.05 && lift > 0.5
            : t.isRainbow && (mode === 'crown' || mode === 'gather') && lift > 0.5;
      const shadowAlpha = showShadow ? Math.max(0.05, (0.34 - lift * 0.0028) * t.alpha) : 0;
      const shadowScale = Math.max(0.42, 1 - lift * 0.006);
      t.shadowEl.style.opacity = shadowAlpha.toFixed(3);
      t.shadowEl.style.transform = `translate3d(${t.x.toFixed(2)}px,${localFloorY.toFixed(2)}px,0) scaleX(${shadowScale.toFixed(3)})`;
    }
  }

  const startVelocities = isDesktop ? [82, -68, 94, -76, 66, -88] : [54, -44, 62, -50, 42, -58];
  const maxInit = Math.max(tileSize * tileDefs.length, trackWidth - tileSize);
  const spacing = maxInit / tileDefs.length;
  const dropHeight = isDesktop ? 56 : 44;

  const dropOrder = [0, 1, 2, 3, 4, 5];
  for (let sh = dropOrder.length - 1; sh > 0; sh--) {
    const pick = Math.floor(Math.random() * (sh + 1));
    [dropOrder[sh], dropOrder[pick]] = [dropOrder[pick], dropOrder[sh]];
  }

  const cleanups: Array<() => void> = [];

  for (let i = 0; i < tileDefs.length; i++) {
    const def = tileDefs[i];

    const shadowEl = document.createElement('div');
    shadowEl.className = 'tile-shadow';
    track.appendChild(shadowEl);

    const el = document.createElement('button');
    el.type = 'button';
    el.className = 'card-tile';
    el.tabIndex = -1;
    el.innerHTML = def.svg;
    track.appendChild(el);

    const svgEl = el.firstChild as SVGElement;
    const orderPos = dropOrder.indexOf(i);

    const tile: TileState = {
      idx: i,
      name: def.name,
      isRainbow: Boolean(def.isRainbow),
      el,
      svgEl,
      shadowEl,
      x: clamp(i * spacing + 4, 0, Math.max(0, trackWidth - tileSize)),
      y: -dropHeight,
      vx: startVelocities[i % startVelocities.length],
      vy: 0,
      g: DEFAULT_G * 1.15,
      surface: 0,
      droppingToFloor: false,
      platformCooldown: 1.4 + i * 0.75,
      coinBumpActive: false,
      savedVx: 0,
      coinHitFired: false,
      airborne: true,
      alpha: 0,
      rot: def.rotateOnAction ? (i % 2 === 0 ? -32 : 32) : 0,
      introRotStart: def.rotateOnAction ? (i % 2 === 0 ? -32 : 32) : 0,
      introDelay: 0.06 + orderPos * 0.095,
      introActive: false,
      introSettled: false,
      introBouncesLeft: 2,
      spinStart: 0,
      spinTarget: 0,
      airTime: 0,
      expectedAirTime: 0.4,
      rotateOnAction: def.rotateOnAction,
      sx: 1,
      sy: 1,
      origin: 'center bottom',
      squashTime: 0,
      squashElapsed: 0,
      crouchTimer: 0,
      pendingLeap: null,
      cooldown: 0,
      bouncesLeft: 1,
      tx: 0,
      ty: 0,
      startX: 0,
      startY: 0,
      startRot: 0,
      targetRot: 0
    };
    tiles.push(tile);
    if (tile.isRainbow) rainbowTile = tile;

    const onClick = () => {
      if (mode === 'hold') {
        if (bubbleVisible) {
          bubbleVisible = false;
          bubbleEl.classList.remove('is-visible');
        }
        startScatter();
        return;
      }
      if (mode !== 'free') return;
      const sign = tile.vx >= 0 ? 1 : -1;
      tile.vx = sign * Math.min(185, Math.abs(tile.vx) + 75);
      tile.bouncesLeft = 1;
      // Clicking a floor tile under THANK YOU, PUNE. launches it right onto the letters!
      const underHeadline = hasLedge && tile.x >= ledgeLeft && tile.x <= ledgeRight - tileSize;
      if (tile.surface === 1 && isUnderCloud(tile.x, 4)) {
        launchCoinBump(tile);
      } else if (tile.surface === 0 && underHeadline) {
        const jumpHeight = Math.abs(ledgeY) + tileSize + 18;
        startLeap(tile, jumpHeight, DEFAULT_G, sign, 0.045, 1);
      } else if (tile.surface === 1) {
        const maxSafe = hasCloud ? Math.max(12, tile.y - (cloudBottomY + tileSize + 4)) : tileSize + cornerPad + LEAP_CLEAR;
        startLeap(tile, Math.min(tileSize + cornerPad + LEAP_CLEAR, maxSafe), DEFAULT_G, sign, 0.045, 1);
      } else {
        startLeap(tile, tileSize + cornerPad + LEAP_CLEAR, DEFAULT_G, sign, 0.045, tile.surface);
      }
    };
    el.addEventListener('click', onClick);
    cleanups.push(() => el.removeEventListener('click', onClick));
  }

  if (cloudEl) {
    const onCloudClick = () => {
      measureLedge();
      const under = tiles.find(
        (ct) => ct.surface === 1 && !ct.airborne && !ct.pendingLeap && isUnderCloud(ct.x, 12)
      );
      if (under && launchCoinBump(under)) {
        return;
      }
      triggerCloudCoin();
      nextCoinIn = 9 + Math.random() * 6;
    };
    cloudEl.addEventListener('click', onCloudClick);
    cleanups.push(() => cloudEl.removeEventListener('click', onCloudClick));
  }

  measureLedge();

  function updateIntro(dt: number) {
    if (!introStarted) return;
    introTimer += dt;
    let allSettled = true;
    const maxPos = Math.max(0, trackWidth - tileSize);

    for (const t of tiles) {
      if (t.introSettled) continue;
      allSettled = false;

      if (introTimer < t.introDelay) continue;
      if (!t.introActive) {
        t.introActive = true;
        t.vy = 0;
        t.g = DEFAULT_G * 1.15;
      }

      t.alpha = Math.min(1, t.alpha + dt * 8.5);
      t.vy += t.g * dt;
      t.y += t.vy * dt;

      if (t.introBouncesLeft === 2 && t.rotateOnAction) {
        const heightP = clamp(-t.y / dropHeight, 0, 1);
        const straightP = clamp((heightP - 0.14) / 0.86, 0, 1);
        t.rot = t.introRotStart * straightP;
      }

      if (t.y >= 0) {
        t.y = 0;
        t.alpha = 1;
        t.rot = 0;
        const anchor = t.x < 4 ? 'left bottom' : t.x > maxPos - 4 ? 'right bottom' : 'center bottom';

        if (t.introBouncesLeft === 2) {
          t.introBouncesLeft = 1;
          t.vy = -Math.abs(t.vy) * 0.38;
          triggerSquash(t, 1.09, 0.89, anchor, 0.13);
        } else if (t.introBouncesLeft === 1 && Math.abs(t.vy) > 65) {
          t.introBouncesLeft = 0;
          t.vy = -Math.abs(t.vy) * 0.32;
          triggerSquash(t, 1.05, 0.94, anchor, 0.11);
        } else {
          t.vy = 0;
          t.g = DEFAULT_G;
          t.airborne = false;
          t.introSettled = true;
          triggerSquash(t, 1.03, 0.97, anchor, 0.09);
        }
      }
    }

    if (allSettled) {
      separateGrounded(maxPos, 0);
      mode = 'free';
      modeTimer = 0;
      nextStackIn = 6.5;
    }
  }

  render();

  const panelRect = panel.getBoundingClientRect();
  let io: IntersectionObserver | null = null;
  if (panelRect.width > 0 && panelRect.top < window.innerHeight && panelRect.bottom > 0) {
    introStarted = true;
  } else if (typeof IntersectionObserver !== 'undefined') {
    io = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (entry.isIntersecting) {
            introStarted = true;
            io?.disconnect();
            io = null;
            break;
          }
        }
      },
      { threshold: 0.05 }
    );
    io.observe(panel);
  } else {
    introStarted = true;
  }

  let ro: ResizeObserver | null = null;
  if (typeof ResizeObserver !== 'undefined') {
    ro = new ResizeObserver(() => {
      updateMetrics();
      render();
    });
    ro.observe(track);
    if (headlineEl) ro.observe(headlineEl);
  }

  const onResize = () => {
    updateMetrics();
    render();
  };
  window.addEventListener('resize', onResize);
  cleanups.push(() => window.removeEventListener('resize', onResize));

  let last = performance.now();

  function step(now: number) {
    if (destroyed) return;
    const dt = Math.min(0.033, Math.max(0, (now - last) / 1000));
    last = now;

    const liveWidth = track.clientWidth;
    const liveDesktop = window.innerWidth >= 1024;
    if (liveWidth && (liveWidth !== trackWidth || liveDesktop !== isDesktop)) {
      updateMetrics();
    } else if (hasLedge) {
      measureLedge();
    }
    const floorMaxPos = Math.max(0, trackWidth - tileSize);
    updateCoins(dt);

    for (const st of tiles) {
      if (st.squashTime > 0) {
        st.squashElapsed += dt;
        const sp = clamp(st.squashElapsed / st.squashTime, 0, 1);
        if (sp >= 1) {
          st.sx = 1;
          st.sy = 1;
          st.squashTime = 0;
        } else {
          const se = easeOutCubic(sp);
          st.sx += (1 - st.sx) * Math.min(1, se * 0.45 + dt * 14);
          st.sy += (1 - st.sy) * Math.min(1, se * 0.45 + dt * 14);
        }
      }
    }

    if (mode === 'intro') {
      updateIntro(dt);
      render();
      rafId = requestAnimationFrame(step);
      return;
    }

    if (mode !== 'free') {
      updateStack(dt);
      render();
      rafId = requestAnimationFrame(step);
      return;
    }

    nextStackIn -= dt;
    nextCoinIn -= dt;
    const stackDue = nextStackIn <= 0;
    if (stackDue) {
      const anyAir = tiles.some((ct) => ct.airborne || ct.pendingLeap);
      if (!anyAir && rainbowTile && trackWidth >= tileSize * 7) {
        startStackSequence();
        render();
        rafId = requestAnimationFrame(step);
        return;
      }
    }

    // Random Mario-style coin-bump: a tile on THANK YOU, PUNE. under the cloud jumps to kiss it
    if (!stackDue && nextCoinIn <= 0 && hasLedge && hasCloud && nextStackIn > 2.2) {
      const candidate = tiles.find(
        (ct) =>
          ct.surface === 1 &&
          !ct.airborne &&
          !ct.pendingLeap &&
          !ct.coinBumpActive &&
          ct.x + tileSize * 0.5 >= cloudLeftX + 10 &&
          ct.x + tileSize * 0.5 <= cloudRightX - 10 &&
          !tiles.some((o) => o !== ct && o.airborne && Math.abs(o.x - ct.x) < tileSize * 1.4)
      );
      if (candidate && launchCoinBump(candidate)) {
        nextCoinIn = 8.5 + Math.random() * 6;
      }
    }

    for (const key of Object.keys(lastPairChoice)) {
      lastPairChoice[key] -= dt;
      if (lastPairChoice[key] <= 0) delete lastPairChoice[key];
    }

    // Limit how many tiles perch on THANK YOU, PUNE. at once so it stays lively & readable
    const onLedgeCount = tiles.filter((ct) => ct.surface === 1).length;

    // 1. Anticipation, velocity regulation, two-level platform jumping & vertical physics
    for (const t of tiles) {
      if (t.cooldown > 0) t.cooldown -= dt;
      if (t.platformCooldown > 0) t.platformCooldown -= dt;

      if (t.pendingLeap) {
        t.crouchTimer -= dt;
        if (t.crouchTimer <= 0) {
          executePendingLeap(t);
        } else {
          t.x = clamp(t.x + t.vx * dt * 0.35, 0, floorMaxPos);
          continue;
        }
      }

      const absV = Math.abs(t.vx);
      if (!t.coinBumpActive) {
        if (absV > MAX_CRUISE) {
          t.vx *= Math.pow(0.35, dt);
        } else if (absV < MIN_SPEED) {
          t.vx = (t.vx < 0 ? -1 : 1) * (MIN_SPEED + 8);
        }
        t.x += t.vx * dt;
      }

      // Grounded on lower floor: occasionally leap UP onto THANK YOU, PUNE.!
      if (
        !t.airborne &&
        t.surface === 0 &&
        hasLedge &&
        !stackDue &&
        onLedgeCount < 2 &&
        t.platformCooldown <= 0 &&
        t.x > ledgeLeft + 12 &&
        t.x < ledgeRight - tileSize - 12 &&
        !tiles.some((o) => o !== t && Math.abs(o.x - t.x) < tileSize * 1.6 && (o.surface === 1 || o.airborne)) &&
        Math.random() < dt * 1.4
      ) {
        const jumpHeight = Math.abs(ledgeY) + tileSize + 14;
        t.platformCooldown = 3.2 + Math.random() * 2.8;
        t.bouncesLeft = 1;
        startLeap(t, jumpHeight, DEFAULT_G, t.vx >= 0 ? 1 : -1, 0.06, 1);
        continue;
      }

      // Grounded on THANK YOU, PUNE.: walk off either edge OR hop back down to bottom floor
      if (!t.airborne && t.surface === 1) {
        const walkedOff = !hasLedge || t.x < ledgeLeft - 2 || t.x > ledgeRight - tileSize + 2;
        const hopDown = stackDue || (t.platformCooldown <= 0 && Math.random() < dt * 0.55);
        if (walkedOff || hopDown) {
          t.surface = 0;
          t.droppingToFloor = true;
          t.airborne = true;
          t.vy = walkedOff ? -90 : -180;
          t.g = DEFAULT_G;
          t.spinStart = t.rot;
          t.spinTarget = t.rotateOnAction ? t.rot + (t.vx >= 0 ? 90 : -90) : t.rot;
          t.airTime = 0;
          t.expectedAirTime = 0.55;
          t.platformCooldown = 2.8 + Math.random() * 2.8;
          t.bouncesLeft = 1;
        }
      }

      if (t.airborne) {
        t.airTime += dt;
        t.vy += t.g * dt;
        t.y += t.vy * dt;

        // Hard cloud collision ceiling: never let any box overlap the cloud body!
        if (hasCloud && isUnderCloud(t.x, 2) && t.y - tileSize <= cloudBottomY && t.y > cloudTopY) {
          t.y = cloudBottomY + tileSize;
          if (t.coinBumpActive && !t.coinHitFired) {
            t.coinHitFired = true;
            triggerCloudCoin();
            triggerSquash(t, 1.09, 0.89, 'center top', 0.13);
            t.vy = Math.max(85, Math.abs(t.vy) * 0.32);
          } else if (t.vy < 0) {
            t.vy = Math.max(60, Math.abs(t.vy) * 0.25);
          }
        }

        if (t.rotateOnAction) {
          const spinP = clamp(t.airTime / t.expectedAirTime, 0, 1);
          const spinE = spinP < 0.5 ? 2 * spinP * spinP : 1 - Math.pow(-2 * spinP + 2, 2) / 2;
          t.rot = t.spinStart + (t.spinTarget - t.spinStart) * spinE;
        }

        const landingY = surfaceFloorY(t.surface);
        const [sMin, sMax] = surfaceBounds(t.surface);

        // If leaping onto THANK YOU, PUNE. and landing outside its width, drop gracefully to floor
        if (t.surface === 1 && t.vy > 0 && t.y >= ledgeY && (t.x < ledgeLeft - 4 || t.x > ledgeRight - tileSize + 4)) {
          t.surface = 0;
          t.droppingToFloor = true;
        }

        // Mid-air head-bounce safety against grounded tiles on same surface
        if (t.vy > 0 && t.y > landingY - tileSize && t.y < landingY) {
          for (const baseTile of tiles) {
            if (baseTile === t || baseTile.airborne || baseTile.surface !== t.surface) continue;
            if (Math.abs(t.x - baseTile.x) < tileSize - 0.5) {
              t.y = landingY - tileSize;
              t.vy = -Math.sqrt(2 * DEFAULT_G * (isDesktop ? 22 : 16));
              t.bouncesLeft = 1;
              triggerSquash(t, 1.0, 0.88, 'center bottom', 0.13);
              triggerSquash(baseTile, 1.0, 0.92, 'center bottom', 0.12);
              break;
            }
          }
        }

        if (t.vy > 0 && t.y >= landingY) {
          t.y = landingY;
          t.rot = Math.round(t.spinTarget / 90) * 90;

          for (const other of tiles) {
            if (other === t || other.airborne || other.surface !== t.surface) continue;
            const sep = Math.abs(t.x - other.x);
            if (sep < tileSize) {
              const pushDir = t.x >= other.x ? 1 : -1;
              const candidate = other.x + pushDir * tileSize;
              if (candidate >= sMin && candidate <= sMax) {
                t.x = candidate;
              } else {
                t.x = clamp(other.x - pushDir * tileSize, sMin, sMax);
              }
            }
          }

          const landAnchor = t.x < sMin + 4 ? 'left bottom' : t.x > sMax - 4 ? 'right bottom' : 'center bottom';
          if (t.bouncesLeft > 0 && Math.abs(t.vy) > 120) {
            t.bouncesLeft -= 1;
            t.vy = -Math.abs(t.vy) * 0.34;
            t.spinStart = t.rot;
            t.spinTarget = t.rot;
            triggerSquash(t, 1.08, 0.9, landAnchor, 0.14);
          } else {
            t.vy = 0;
            t.g = DEFAULT_G;
            t.airborne = false;
            t.droppingToFloor = false;
            if (t.coinBumpActive) {
              t.coinBumpActive = false;
              t.coinHitFired = false;
              t.vx = t.savedVx || MIN_SPEED;
            }
            t.bouncesLeft = 1;
            triggerSquash(t, 1.06, 0.92, landAnchor, 0.13);
          }
        }
      }

      // 2. Wall bounces on lower floor — zero overhang
      if (t.x <= 0) {
        t.x = 0;
        if (t.vx < 0) {
          t.vx = -t.vx;
          triggerSquash(t, 0.85, 1.13, 'left bottom', 0.15);
          if (!t.airborne && !t.pendingLeap && !stackDue && Math.random() < 0.32) {
            t.bouncesLeft = 0;
            startLeap(t, isDesktop ? 16 : 11, DEFAULT_G, 0, 0, t.surface);
          }
        }
      } else if (t.x >= floorMaxPos) {
        t.x = floorMaxPos;
        if (t.vx > 0) {
          t.vx = -t.vx;
          triggerSquash(t, 0.85, 1.13, 'right bottom', 0.15);
          if (!t.airborne && !t.pendingLeap && !stackDue && Math.random() < 0.32) {
            t.bouncesLeft = 0;
            startLeap(t, isDesktop ? 16 : 11, DEFAULT_G, 0, 0, t.surface);
          }
        }
      }
    }

    // 3. Predictive pair interactions on same platform (stop new leapfrogs once stackDue!)
    for (let aIdx = 0; aIdx < tiles.length; aIdx++) {
      for (let bIdx = aIdx + 1; bIdx < tiles.length; bIdx++) {
        const a = tiles[aIdx];
        const b = tiles[bIdx];
        if (a.surface !== b.surface) continue;
        const left = a.x <= b.x ? a : b;
        const right = left === a ? b : a;
        const edgeGap = right.x - (left.x + tileSize);
        const closingSpeed = left.vx - right.vx;
        const pairKey = `${Math.min(a.idx, b.idx)}-${Math.max(a.idx, b.idx)}`;
        const [sMin, sMax] = surfaceBounds(left.surface);

        if (left.airborne || right.airborne || left.pendingLeap || right.pendingLeap) continue;
        if (closingSpeed <= 0) continue;

        if (!stackDue && edgeGap > 0 && edgeGap <= JUMP_LEAD && !lastPairChoice[pairKey]) {
          // Never launch a leapfrog right under the cloud or when another tile is already airborne nearby
          const underCloudNow =
            left.surface === 1 && hasCloud && (isUnderCloud(left.x, 8) || isUnderCloud(right.x, 8));
          const crowdedAir = tiles.some(
            (o) => o !== left && o !== right && o.airborne && Math.abs(o.x - left.x) < tileSize * 2.4
          );
          if (!underCloudNow && !crowdedAir && Math.random() < JUMP_PROB) {
            const leaper = Math.abs(left.vx) >= Math.abs(right.vx) ? left : right;
            const under = leaper === left ? right : left;
            const dir = leaper.vx >= 0 ? 1 : -1;

            const landingOk =
              (dir > 0 && under.x + tileSize * 2 + 12 <= sMax) ||
              (dir < 0 && under.x - tileSize - 12 >= sMin);

            if (landingOk) {
              const relV = Math.max(60, closingSpeed);
              const centerDist = tileSize + edgeGap;
              const tPeak = centerDist / relV;
              const tEdge = edgeGap / relV;
              const pad = leaper.rotateOnAction ? cornerPad : 2;
              const edgeFactor = Math.max(0.48, 1 - Math.pow(1 - tEdge / tPeak, 2));
              const minHeightForEdge = (tileSize + pad + 4) / edgeFactor;
              const peakH = clamp(
                Math.max(tileSize + pad + LEAP_CLEAR, minHeightForEdge),
                tileSize + pad + LEAP_CLEAR,
                isDesktop ? 56 : 38
              );
              const exactG = clamp((2 * peakH) / (tPeak * tPeak), 720, 1800);

              leaper.bouncesLeft = 1;
              startLeap(leaper, peakH, exactG, dir, 0.03, leaper.surface);
              lastPairChoice[pairKey] = 0.8;
              continue;
            }
          }
          lastPairChoice[pairKey] = 0.6;
        }

        if (edgeGap <= 0) {
          const mid = (left.x + tileSize + right.x) * 0.5;
          left.x = mid - tileSize;
          right.x = mid;

          if (left.x < sMin) {
            const shiftR = sMin - left.x;
            left.x = sMin;
            right.x = Math.min(sMax, right.x + shiftR);
          } else if (right.x > sMax) {
            const shiftL = right.x - sMax;
            right.x = sMax;
            left.x = Math.max(sMin, left.x - shiftL);
          }

          const oldLv = left.vx;
          const oldRv = right.vx;
          left.vx = oldRv;
          right.vx = oldLv;

          triggerSquash(left, 0.86, 1.12, 'right bottom', 0.14);
          triggerSquash(right, 0.86, 1.12, 'left bottom', 0.14);

          if (left.rotateOnAction) left.rot = Math.round((left.rot - 90) / 90) * 90;
          if (right.rotateOnAction) right.rot = Math.round((right.rot + 90) / 90) * 90;
          lastPairChoice[pairKey] = 0.4;
        }
      }
    }

    // 4. Hard grounded + airborne separation & wall safety pass
    separateGrounded(floorMaxPos, 0);
    if (hasLedge) separateGrounded(Math.max(ledgeLeft, ledgeRight - tileSize), 1);
    separateAirborne(floorMaxPos);
    for (const s of tiles) {
      s.x = clamp(s.x, 0, floorMaxPos);
    }

    render();
    rafId = requestAnimationFrame(step);
  }

  rafId = requestAnimationFrame(step);

  return {
    destroy() {
      destroyed = true;
      if (rafId !== null) cancelAnimationFrame(rafId);
      if (cloudBumpTimer !== null) window.clearTimeout(cloudBumpTimer);
      cloudEl?.classList.remove('is-bumped');
      for (const c of activeCoins) c.el.remove();
      activeCoins.length = 0;
      io?.disconnect();
      ro?.disconnect();
      cleanups.forEach((fn) => fn());
      track.innerHTML = '';
    }
  };
}
