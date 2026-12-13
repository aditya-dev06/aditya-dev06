/* ==========================================================================
   Aditya Prakash — Living Architectural Studio & AdityaOS Runtime
   - Live 60fps Day -> Evening Sunset -> Starry Rainy Night Weather Engine
   - Real Working Analog Clock (System Time)
   - Functional Interactive Brass Lamp + Synthesized Web Audio
   - Procedural Swaying L-System Git Bonsai
   - Real Illustrated Book Covers Inspector
   - AdityaOS: Personal Folder, 3 Playable Games, Interactive Terminal, ML Lab
   ========================================================================== */

(() => {
  'use strict';

  /* ----------------------------- STATE ----------------------------- */
  const state = {
    simHour: 21.8,          // Start in cozy rainy night, smoothly cycling through Dawn -> Day -> Sunset -> Night
    autoCycle: true,
    syncRealTime: false,
    lampOn: true,
    lampManualOverride: false,
    monitorZoomed: false,
    soundEnabled: false,
    activeApp: 'desktop',
    activeGame: 'snake',
    bonsaiShake: 0,
    repoLanguages: [
      { name: 'JavaScript', pct: 44.11, color: '#F1E05A' },
      { name: 'Python',     pct: 36.04, color: '#3572A5' },
      { name: 'TypeScript', pct: 8.11,  color: '#3178C6' },
      { name: 'CSS',        pct: 8.10,  color: '#663399' },
      { name: 'HTML',       pct: 3.56,  color: '#E34C26' },
      { name: 'Java',       pct: 0.06,  color: '#B07219' },
      { name: 'PowerShell', pct: 0.02,  color: '#012456' },
    ],
    repoLangSource: 'verified snapshot',
  };

  /* ----------------------------- DOM REFS ----------------------------- */
  const viewport = document.getElementById('studio-viewport');
  const skyCanvas = document.getElementById('sky-canvas');
  const skyCtx = skyCanvas.getContext('2d');
  const bonsaiCanvas = document.getElementById('bonsai-canvas');
  const bonsaiCtx = bonsaiCanvas.getContext('2d');

  const clockHourEl = document.getElementById('clock-hour');
  const clockMinEl = document.getElementById('clock-min');
  const clockSecEl = document.getElementById('clock-sec');
  const clockDigitalEl = document.getElementById('clock-digital');
  const osClockEl = document.getElementById('os-clock');

  const timeScrubber = document.getElementById('time-scrubber');
  const hudTimeLabel = document.getElementById('hud-time-label');
  const btnAutoCycle = document.getElementById('btn-auto-cycle');
  const btnRealTime = document.getElementById('btn-real-time');
  const hudLampBtn = document.getElementById('hud-lamp-btn');
  const deskLampBtn = document.getElementById('desk-lamp-btn');
  const hudZoomBtn = document.getElementById('hud-zoom-btn');
  const monitorZoomBtn = document.getElementById('monitor-zoom-btn');
  const desktopZoomCta = document.getElementById('desktop-zoom-cta');
  const monitorRig = document.getElementById('monitor-rig');
  const hudSoundBtn = document.getElementById('hud-sound-btn');

  /* ----------------------------- SYNTHESIZED WEB AUDIO ----------------------------- */
  let audioCtx = null;
  let rainGain = null;

  function ensureAudio() {
    if (!audioCtx) {
      const AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return null;
      audioCtx = new AC();

      // Gentle filtered rain noise loop
      const bufSize = audioCtx.sampleRate * 2;
      const buffer = audioCtx.createBuffer(1, bufSize, audioCtx.sampleRate);
      const data = buffer.getChannelData(0);
      let last = 0;
      for (let i = 0; i < bufSize; i++) {
        const white = Math.random() * 2 - 1;
        data[i] = (last + 0.03 * white) / 1.03;
        last = data[i];
        data[i] *= 2.2;
      }
      const noise = audioCtx.createBufferSource();
      noise.buffer = buffer;
      noise.loop = true;
      const filter = audioCtx.createBiquadFilter();
      filter.type = 'bandpass';
      filter.frequency.value = 950;
      filter.Q.value = 0.7;

      rainGain = audioCtx.createGain();
      rainGain.gain.value = 0;

      noise.connect(filter);
      filter.connect(rainGain);
      rainGain.connect(audioCtx.destination);
      noise.start();
    }
    if (audioCtx.state === 'suspended') {
      audioCtx.resume().catch(() => {});
    }
    return audioCtx;
  }

  function playSwitchClick(pitch = 680) {
    if (!state.soundEnabled) return;
    const ctx = ensureAudio();
    if (!ctx) return;
    const osc = ctx.createOscillator();
    const g = ctx.createGain();
    osc.type = 'triangle';
    osc.frequency.setValueAtTime(pitch, ctx.currentTime);
    osc.frequency.exponentialRampToValueAtTime(140, ctx.currentTime + 0.045);
    g.gain.setValueAtTime(0.16, ctx.currentTime);
    g.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.05);
    osc.connect(g);
    g.connect(ctx.destination);
    osc.start();
    osc.stop(ctx.currentTime + 0.055);
  }

  function updateRainAudio(rainIntensity) {
    if (!rainGain || !audioCtx) return;
    const target = state.soundEnabled ? rainIntensity * 0.09 : 0;
    rainGain.gain.setTargetAtTime(target, audioCtx.currentTime, 0.25);
  }

  /* ----------------------------- COLOR & MATH HELPERS ----------------------------- */
  function clamp(v, lo, hi) {
    return Math.max(lo, Math.min(hi, v));
  }

  function lerp(a, b, t) {
    return a + (b - a) * t;
  }

  function lerpRGB(c1, c2, t) {
    const r = Math.round(lerp(c1[0], c2[0], t));
    const g = Math.round(lerp(c1[1], c2[1], t));
    const b = Math.round(lerp(c1[2], c2[2], t));
    return `rgb(${r}, ${g}, ${b})`;
  }

  function sampleColorStops(stops, hour) {
    const h = ((hour % 24) + 24) % 24;
    for (let i = 0; i < stops.length - 1; i++) {
      const a = stops[i];
      const b = stops[i + 1];
      if (h >= a.h && h <= b.h) {
        const t = (h - a.h) / Math.max(0.0001, b.h - a.h);
        return [
          lerp(a.c[0], b.c[0], t),
          lerp(a.c[1], b.c[1], t),
          lerp(a.c[2], b.c[2], t),
        ];
      }
    }
    return stops[0].c;
  }

  /* ----------------------------- DAY -> EVENING -> NIGHT SKY ENGINE ----------------------------- */
  const SKY_TOP_STOPS = [
    { h: 0,    c: [7, 12, 23] },
    { h: 5,    c: [14, 22, 42] },
    { h: 6.5,  c: [68, 92, 146] },
    { h: 9.5,  c: [118, 182, 232] },
    { h: 14,   c: [106, 174, 230] },
    { h: 17.5, c: [64, 90, 142] },
    { h: 18.8, c: [32, 40, 74] },
    { h: 20.5, c: [9, 15, 28] },
    { h: 24,   c: [7, 12, 23] },
  ];

  const SKY_MID_STOPS = [
    { h: 0,    c: [18, 30, 54] },
    { h: 5,    c: [32, 42, 70] },
    { h: 6.5,  c: [186, 126, 118] },
    { h: 9.5,  c: [198, 226, 246] },
    { h: 14,   c: [190, 222, 245] },
    { h: 17.5, c: [198, 112, 92] },
    { h: 18.8, c: [140, 68, 80] },
    { h: 20.5, c: [20, 34, 58] },
    { h: 24,   c: [18, 30, 54] },
  ];

  const SKY_BOT_STOPS = [
    { h: 0,    c: [30, 46, 72] },
    { h: 5,    c: [62, 58, 86] },
    { h: 6.5,  c: [248, 198, 150] },
    { h: 9.5,  c: [250, 234, 208] },
    { h: 14,   c: [238, 240, 238] },
    { h: 17.5, c: [248, 166, 98] },
    { h: 18.8, c: [232, 128, 82] },
    { h: 20.5, c: [32, 48, 74] },
    { h: 24,   c: [30, 46, 72] },
  ];

  const WALL_TOP_STOPS = [
    { h: 0,    c: [18, 24, 35] },
    { h: 5.5,  c: [28, 34, 48] },
    { h: 7.5,  c: [228, 220, 206] },
    { h: 11,   c: [244, 240, 232] },
    { h: 16,   c: [236, 228, 214] },
    { h: 18.2, c: [110, 82, 86] },
    { h: 20,   c: [22, 29, 42] },
    { h: 24,   c: [18, 24, 35] },
  ];

  const WALL_BOT_STOPS = [
    { h: 0,    c: [26, 33, 47] },
    { h: 5.5,  c: [38, 44, 58] },
    { h: 7.5,  c: [214, 204, 188] },
    { h: 11,   c: [232, 224, 210] },
    { h: 16,   c: [220, 208, 192] },
    { h: 18.2, c: [78, 58, 66] },
    { h: 20,   c: [28, 36, 52] },
    { h: 24,   c: [26, 33, 47] },
  ];

  // Procedural sky objects
  const stars = Array.from({ length: 82 }, (_, i) => ({
    x: (Math.sin(i * 127.1) * 0.5 + 0.5) * 900,
    y: (Math.sin(i * 311.7) * 0.5 + 0.5) * 280,
    r: 0.8 + (i % 4) * 0.45,
    speed: 1.2 + (i % 7) * 0.45,
    phase: i * 1.7,
    warm: i % 5 === 0,
  }));

  const clouds = [
    { x: 120, y: 110, s: 1.15, v: 6.5 },
    { x: 460, y: 148, s: 0.95, v: 4.8 },
    { x: 740, y: 92,  s: 0.82, v: 7.2 },
  ];

  const raindrops = Array.from({ length: 95 }, () => ({
    x: Math.random() * 960,
    y: Math.random() * 460,
    len: 14 + Math.random() * 20,
    speed: 360 + Math.random() * 220,
    op: 0.16 + Math.random() * 0.34,
  }));

  const glassDrops = Array.from({ length: 18 }, () => ({
    x: 40 + Math.random() * 820,
    y: Math.random() * 400,
    r: 1.5 + Math.random() * 2.2,
    speed: 7 + Math.random() * 14,
  }));

  const petals = Array.from({ length: 24 }, () => ({
    x: Math.random() * 940,
    y: Math.random() * 440,
    vx: -26 - Math.random() * 22,
    vy: 18 + Math.random() * 20,
    rot: Math.random() * Math.PI * 2,
    vr: (Math.random() - 0.5) * 2.4,
    size: 4 + Math.random() * 3.5,
  }));

  const birds = Array.from({ length: 4 }, (_, i) => ({
    x: 100 + i * 38,
    y: 95 + (i % 2) * 18,
    speed: 32 + i * 3,
    phase: i * 1.3,
  }));

  const buildings = [
    { x: 10,  w: 62, h: 112 }, { x: 78,  w: 74, h: 144 }, { x: 158, w: 54, h: 96 },
    { x: 218, w: 84, h: 132 }, { x: 308, w: 66, h: 108 }, { x: 380, w: 92, h: 158 },
    { x: 478, w: 68, h: 116 }, { x: 552, w: 82, h: 138 }, { x: 640, w: 62, h: 100 },
    { x: 708, w: 94, h: 148 }, { x: 808, w: 88, h: 114 },
  ].map((b, bi) => {
    const wins = [];
    for (let wy = 14; wy < b.h - 14; wy += 16) {
      for (let wx = 10; wx < b.w - 14; wx += 14) {
        const seed = Math.sin(bi * 41 + wy * 13 + wx * 7);
        if (seed > 0.15) {
          wins.push({ wx, wy, warm: seed > 0.42, phase: Math.abs(seed) * 10 });
        }
      }
    }
    return { ...b, wins };
  });

  function updateRoomLighting(hour) {
    const h = ((hour % 24) + 24) % 24;
    const isDay = h >= 7.0 && h < 17.0;
    const isEvening = h >= 17.0 && h < 19.6;
    const isDawn = h >= 5.2 && h < 7.0;
    const isNight = !isDay && !isEvening && !isDawn;

    let phaseName = 'night';
    let label = 'RAINY NIGHT';
    if (isDay) { phaseName = 'day'; label = h < 12 ? 'MORNING' : 'AFTERNOON'; }
    else if (isEvening) { phaseName = 'evening'; label = 'GOLDEN SUNSET'; }
    else if (isDawn) { phaseName = 'dawn'; label = 'DAWN'; }

    viewport.dataset.phase = phaseName;

    // Auto-switch desk lamp on at evening/night unless user manually toggled it
    if (!state.lampManualOverride) {
      const shouldLampBeOn = isNight || isEvening;
      if (shouldLampBeOn !== state.lampOn) {
        setLamp(shouldLampBeOn, false);
      }
    }

    const wallTop = sampleColorStops(WALL_TOP_STOPS, h);
    const wallBot = sampleColorStops(WALL_BOT_STOPS, h);
    const luma = (wallTop[0] * 0.299 + wallTop[1] * 0.587 + wallTop[2] * 0.114) / 255;

    const nightAlpha = clamp(1 - luma * 1.15, 0, 1);
    const sunAlpha = isDay ? 0.85 : isEvening ? 0.55 : isDawn ? 0.35 : 0;

    const root = document.documentElement.style;
    root.setProperty('--wall-top', `rgb(${wallTop.map(Math.round).join(',')})`);
    root.setProperty('--wall-bot', `rgb(${wallBot.map(Math.round).join(',')})`);
    root.setProperty('--desk-top', lerpRGB([56, 38, 27], [178, 134, 92], luma));
    root.setProperty('--desk-bot', lerpRGB([32, 21, 14], [128, 92, 58], luma));
    root.setProperty('--ink', luma > 0.55 ? '#141c28' : '#f2f5f9');
    root.setProperty('--ink-soft', luma > 0.55 ? '#485669' : '#a4b1c2');
    root.setProperty('--accent', luma > 0.55 ? '#b45309' : '#e8af5a');
    root.setProperty('--sun-alpha', sunAlpha.toFixed(2));
    root.setProperty('--night-alpha', nightAlpha.toFixed(2));

    const hh = String(Math.floor(h)).padStart(2, '0');
    const mm = String(Math.floor((h % 1) * 60)).padStart(2, '0');
    hudTimeLabel.textContent = `${hh}:${mm} · ${label}`;
    if (document.activeElement !== timeScrubber) {
      timeScrubber.value = h.toFixed(2);
    }

    const rainIntensity = isNight ? 1.0 : (h >= 19.2 && h < 20.2 ? (h - 19.2) : 0);
    updateRainAudio(rainIntensity);
    return { h, nightAlpha, isDay, isEvening, isNight, rainIntensity };
  }

  function renderSky(dt, nowSec) {
    const W = skyCanvas.width;
    const H = skyCanvas.height;
    const { h, nightAlpha, isEvening, rainIntensity } = updateRoomLighting(state.simHour);

    // 1. Multi-stop smooth sky gradient
    const cTop = sampleColorStops(SKY_TOP_STOPS, h);
    const cMid = sampleColorStops(SKY_MID_STOPS, h);
    const cBot = sampleColorStops(SKY_BOT_STOPS, h);
    const grad = skyCtx.createLinearGradient(0, 0, 0, H);
    grad.addColorStop(0, `rgb(${cTop.map(Math.round).join(',')})`);
    grad.addColorStop(0.56, `rgb(${cMid.map(Math.round).join(',')})`);
    grad.addColorStop(1, `rgb(${cBot.map(Math.round).join(',')})`);
    skyCtx.fillStyle = grad;
    skyCtx.fillRect(0, 0, W, H);

    // 2. Twinkling Stars (visible during dusk/night)
    const starVis = clamp((nightAlpha - 0.35) / 0.55, 0, 1);
    if (starVis > 0.02) {
      for (const s of stars) {
        const tw = 0.35 + 0.65 * (0.5 + 0.5 * Math.sin(nowSec * s.speed + s.phase));
        skyCtx.fillStyle = s.warm
          ? `rgba(255, 241, 206, ${(tw * starVis).toFixed(2)})`
          : `rgba(218, 234, 255, ${(tw * starVis).toFixed(2)})`;
        skyCtx.beginPath();
        skyCtx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
        skyCtx.fill();
      }
    }

    // 3. Sun Trajectory (6:00 -> 19:15)
    if (h >= 5.6 && h <= 19.4) {
      const u = (h - 5.6) / (19.4 - 5.6);
      const sx = lerp(90, 810, u);
      const sy = 330 - Math.sin(u * Math.PI) * 250;
      const sunHalo = skyCtx.createRadialGradient(sx, sy, 8, sx, sy, 115);
      sunHalo.addColorStop(0, isEvening ? 'rgba(255, 198, 110, 0.85)' : 'rgba(255, 246, 204, 0.82)');
      sunHalo.addColorStop(0.4, isEvening ? 'rgba(246, 134, 78, 0.28)' : 'rgba(255, 224, 146, 0.24)');
      sunHalo.addColorStop(1, 'rgba(255, 200, 120, 0)');
      skyCtx.fillStyle = sunHalo;
      skyCtx.beginPath();
      skyCtx.arc(sx, sy, 115, 0, Math.PI * 2);
      skyCtx.fill();

      skyCtx.fillStyle = isEvening ? '#FFE2A8' : '#FFF8DC';
      skyCtx.beginPath();
      skyCtx.arc(sx, sy, 26, 0, Math.PI * 2);
      skyCtx.fill();
    }

    // 4. Crescent Moon Trajectory (19:00 -> 5:45)
    const moonH = h >= 19.0 ? h - 19.0 : (h <= 6.0 ? h + 5.0 : -1);
    if (moonH >= 0 && moonH <= 11.0) {
      const u = moonH / 11.0;
      const mx = lerp(130, 775, u);
      const my = 260 - Math.sin(u * Math.PI) * 185;
      const mGlow = skyCtx.createRadialGradient(mx, my, 6, mx, my, 58);
      mGlow.addColorStop(0, 'rgba(251, 236, 198, 0.36)');
      mGlow.addColorStop(1, 'rgba(251, 236, 198, 0)');
      skyCtx.fillStyle = mGlow;
      skyCtx.beginPath();
      skyCtx.arc(mx, my, 58, 0, Math.PI * 2);
      skyCtx.fill();

      // Clean true crescent moon using offscreen alpha cutout (zero dark circle halo artifact!)
      if (!renderSky.moonBuf) {
        renderSky.moonBuf = document.createElement('canvas');
        renderSky.moonBuf.width = 56;
        renderSky.moonBuf.height = 56;
        const mctx = renderSky.moonBuf.getContext('2d');
        mctx.fillStyle = '#FBEBC4';
        mctx.beginPath();
        mctx.arc(28, 28, 21, 0, Math.PI * 2);
        mctx.fill();
        mctx.globalCompositeOperation = 'destination-out';
        mctx.beginPath();
        mctx.arc(37, 23, 18, 0, Math.PI * 2);
        mctx.fill();
      }
      skyCtx.drawImage(renderSky.moonBuf, mx - 28, my - 28);
    }

    // 5. Layered Drifting Clouds Tinted by Time-of-Day
    const cloudColor = isEvening
      ? 'rgba(248, 174, 132, 0.65)'
      : nightAlpha > 0.6
        ? 'rgba(62, 82, 114, 0.24)'
        : 'rgba(255, 253, 248, 0.82)';
    skyCtx.fillStyle = cloudColor;
    for (const cl of clouds) {
      cl.x += cl.v * dt;
      if (cl.x > W + 150) cl.x = -150;
      skyCtx.beginPath();
      skyCtx.arc(cl.x, cl.y, 26 * cl.s, 0, Math.PI * 2);
      skyCtx.arc(cl.x + 28 * cl.s, cl.y - 10 * cl.s, 32 * cl.s, 0, Math.PI * 2);
      skyCtx.arc(cl.x + 62 * cl.s, cl.y - 2 * cl.s, 24 * cl.s, 0, Math.PI * 2);
      skyCtx.arc(cl.x + 84 * cl.s, cl.y + 8 * cl.s, 18 * cl.s, 0, Math.PI * 2);
      skyCtx.fill();
    }

    // 6. Gliding Birds (Morning & Afternoon)
    if (h >= 6.5 && h <= 18.2) {
      skyCtx.strokeStyle = isEvening ? 'rgba(72, 42, 48, 0.72)' : 'rgba(54, 80, 109, 0.72)';
      skyCtx.lineWidth = 1.8;
      skyCtx.lineCap = 'round';
      for (const b of birds) {
        b.x += b.speed * dt;
        if (b.x > W + 60) b.x = -50;
        const flap = Math.sin(nowSec * 6.5 + b.phase) * 4;
        skyCtx.beginPath();
        skyCtx.moveTo(b.x - 9, b.y + flap);
        skyCtx.quadraticCurveTo(b.x - 4, b.y - 4, b.x, b.y);
        skyCtx.quadraticCurveTo(b.x + 4, b.y - 4, b.x + 9, b.y + flap);
        skyCtx.stroke();
      }
    }

    // 7. Distant Hills + Architectural City Skyline
    skyCtx.fillStyle = lerpRGB([20, 32, 50], [148, 178, 206], 1 - nightAlpha);
    skyCtx.beginPath();
    skyCtx.moveTo(0, H);
    skyCtx.lineTo(0, H - 105);
    skyCtx.quadraticCurveTo(220, H - 148, 440, H - 110);
    skyCtx.quadraticCurveTo(680, H - 155, W, H - 115);
    skyCtx.lineTo(W, H);
    skyCtx.closePath();
    skyCtx.fill();

    const bldgColor = lerpRGB([13, 21, 35], [116, 146, 174], 1 - nightAlpha);
    const winLightAlpha = clamp((nightAlpha - 0.25) / 0.6, 0, 1);
    for (const b of buildings) {
      skyCtx.fillStyle = bldgColor;
      skyCtx.fillRect(b.x, H - b.h, b.w, b.h);
      if (winLightAlpha > 0.04) {
        for (const w of b.wins) {
          const flick = Math.sin(nowSec * 0.4 + w.phase) > -0.82 ? 1 : 0.2;
          skyCtx.fillStyle = w.warm
            ? `rgba(248, 198, 108, ${(winLightAlpha * flick * 0.85).toFixed(2)})`
            : `rgba(156, 196, 238, ${(winLightAlpha * flick * 0.65).toFixed(2)})`;
          skyCtx.fillRect(b.x + w.wx, H - b.h + w.wy, 5.5, 7);
        }
      }
    }

    // 8. Drifting Sakura Petals (Day & Evening)
    if (nightAlpha < 0.72) {
      const pAlpha = clamp(1 - nightAlpha * 1.2, 0, 0.9);
      for (const p of petals) {
        p.x += p.vx * dt;
        p.y += p.vy * dt;
        p.rot += p.vr * dt;
        if (p.y > H + 12 || p.x < -12) {
          p.x = Math.random() * (W + 120);
          p.y = -10;
        }
        skyCtx.save();
        skyCtx.translate(p.x, p.y);
        skyCtx.rotate(p.rot);
        skyCtx.fillStyle = `rgba(245, 168, 190, ${pAlpha.toFixed(2)})`;
        skyCtx.beginPath();
        skyCtx.ellipse(0, 0, p.size, p.size * 0.52, 0, 0, Math.PI * 2);
        skyCtx.fill();
        skyCtx.restore();
      }
    }

    // 9. Realistic Slanted Night Rain + Sliding Glass Droplets
    if (rainIntensity > 0.02) {
      skyCtx.strokeStyle = `rgba(194, 218, 244, ${(0.38 * rainIntensity).toFixed(2)})`;
      skyCtx.lineWidth = 1.2;
      skyCtx.beginPath();
      for (const r of raindrops) {
        r.x -= r.speed * 0.26 * dt;
        r.y += r.speed * dt;
        if (r.y > H + 20 || r.x < -30) {
          r.x = Math.random() * (W + 140);
          r.y = -20;
        }
        skyCtx.moveTo(r.x, r.y);
        skyCtx.lineTo(r.x - r.len * 0.26, r.y + r.len);
      }
      skyCtx.stroke();

      // Sliding droplets on glass pane
      skyCtx.fillStyle = `rgba(218, 234, 250, ${(0.32 * rainIntensity).toFixed(2)})`;
      for (const d of glassDrops) {
        d.y += d.speed * dt;
        if (d.y > H) {
          d.y = -4;
          d.x = 30 + Math.random() * (W - 60);
        }
        skyCtx.beginPath();
        skyCtx.arc(d.x, d.y, d.r, 0, Math.PI * 2);
        skyCtx.fill();
      }
    }
  }

  /* ----------------------------- PROCEDURAL L-SYSTEM BONSAI ----------------------------- */
  function renderBonsai(nowSec) {
    const ctx = bonsaiCtx;
    const W = bonsaiCanvas.width;
    const H = bonsaiCanvas.height;
    ctx.clearRect(0, 0, W, H);

    state.bonsaiShake *= 0.92;
    const sway = Math.sin(nowSec * 1.1) * 0.035 + Math.sin(nowSec * 18) * state.bonsaiShake;
    const isNight = viewport.dataset.phase === 'night';

    function drawBranch(x, y, len, ang, width, depth, seed) {
      const a = ang + sway * (5 - depth);
      const x2 = x + Math.cos(a) * len;
      const y2 = y - Math.sin(a) * len;

      ctx.strokeStyle = isNight ? '#443025' : '#5e4132';
      ctx.lineWidth = width;
      ctx.lineCap = 'round';
      ctx.beginPath();
      ctx.moveTo(x, y);
      ctx.quadraticCurveTo((x + x2) / 2 + Math.sin(seed) * 3, (y + y2) / 2, x2, y2);
      ctx.stroke();

      if (depth <= 0) {
        const cols = isNight
          ? ['#2a5d44', '#397858', '#4b916b', '#d19e49']
          : ['#2e6f4e', '#409064', '#58ab78', '#f2a4b8'];
        for (let i = 0; i < 4; i++) {
          const ox = Math.sin(seed * 7 + i * 2.1) * 10;
          const oy = Math.cos(seed * 5 + i * 1.9) * 5;
          ctx.fillStyle = cols[(Math.abs(Math.floor(seed * 13)) + i) % cols.length];
          ctx.beginPath();
          ctx.ellipse(x2 + ox, y2 + oy, 8.5, 5, 0, 0, Math.PI * 2);
          ctx.fill();
        }
        return;
      }
      drawBranch(x2, y2, len * 0.74, a + 0.44, width * 0.68, depth - 1, seed + 1.7);
      drawBranch(x2, y2, len * 0.71, a - 0.39, width * 0.66, depth - 1, seed + 3.1);
    }

    drawBranch(W * 0.5, H - 30, 31, Math.PI * 0.47, 7.2, 4, 1.0);

    // Ceramic Terracotta Pot
    ctx.fillStyle = '#a85a40';
    ctx.beginPath();
    ctx.moveTo(W * 0.5 - 32, H - 30);
    ctx.lineTo(W * 0.5 + 32, H - 30);
    ctx.lineTo(W * 0.5 + 24, H - 8);
    ctx.lineTo(W * 0.5 - 24, H - 8);
    ctx.closePath();
    ctx.fill();

    ctx.fillStyle = '#c47254';
    ctx.fillRect(W * 0.5 - 36, H - 34, 72, 6);
    ctx.fillStyle = '#3b6e4c';
    ctx.beginPath();
    ctx.ellipse(W * 0.5, H - 34, 24, 4, 0, 0, Math.PI * 2);
    ctx.fill();
  }

  /* ----------------------------- REAL WORKING ANALOG CLOCK ----------------------------- */
  function updateRealClock() {
    const now = new Date();
    const ms = now.getMilliseconds();
    const sec = now.getSeconds() + ms / 1000;
    const min = now.getMinutes() + sec / 60;
    const hr = (now.getHours() % 12) + min / 60;

    clockSecEl.setAttribute('transform', `rotate(${(sec * 6).toFixed(2)} 50 50)`);
    clockMinEl.setAttribute('transform', `rotate(${(min * 6).toFixed(2)} 50 50)`);
    clockHourEl.setAttribute('transform', `rotate(${(hr * 30).toFixed(2)} 50 50)`);

    const hh = String(now.getHours()).padStart(2, '0');
    const mm = String(now.getMinutes()).padStart(2, '0');
    const ss = String(now.getSeconds()).padStart(2, '0');
    clockDigitalEl.textContent = `${hh}:${mm}:${ss}`;
    osClockEl.textContent = `${hh}:${mm}`;
  }

  /* ----------------------------- INTERACTIVE LAMP, MUG, CAT, BOOKS ----------------------------- */
  function setLamp(on, manual = true) {
    state.lampOn = on;
    if (manual) state.lampManualOverride = true;
    viewport.dataset.lamp = on ? 'on' : 'off';
    document.documentElement.style.setProperty('--lamp-on', on ? '1' : '0');
    deskLampBtn.setAttribute('aria-pressed', String(on));
    hudLampBtn.textContent = `💡 Lamp: ${on ? 'ON' : 'OFF'}`;
    hudLampBtn.classList.toggle('active', on);
    if (manual) playSwitchClick(on ? 720 : 480);
  }

  deskLampBtn.addEventListener('click', () => setLamp(!state.lampOn, true));
  hudLampBtn.addEventListener('click', () => setLamp(!state.lampOn, true));

  document.getElementById('coffee-mug-btn').addEventListener('click', (e) => {
    const btn = e.currentTarget;
    btn.classList.remove('burst');
    void btn.offsetWidth;
    btn.classList.add('burst');
    playSwitchClick(520);
    setTimeout(() => btn.classList.remove('burst'), 2800);
  });

  document.getElementById('desk-cat-btn').addEventListener('click', (e) => {
    const btn = e.currentTarget;
    btn.classList.remove('petted');
    void btn.offsetWidth;
    btn.classList.add('petted');
    playSwitchClick(840);
    setTimeout(() => btn.classList.remove('petted'), 1200);
  });

  document.getElementById('bonsai-btn').addEventListener('click', () => {
    state.bonsaiShake = 0.08;
    playSwitchClick(600);
  });

  /* ----------------------------- REAL BOOK COVERS DATABASE ----------------------------- */
  const BOOKS = {
    'deep-learning': {
      title: 'Deep Learning',
      author: 'Ian Goodfellow, Yoshua Bengio & Aaron Courville',
      publisher: 'MIT PRESS',
      topic: 'AI / NEURAL NETWORKS',
      bg: 'linear-gradient(145deg, #1b314d, #101f33)',
      notes: 'My go-to theoretical anchor for backpropagation, regularization, convolutional architectures, and sequence modeling as I learn modern deep learning.',
    },
    'fluent-python': {
      title: 'Fluent Python',
      author: 'Luciano Ramalho',
      publisher: "O'REILLY",
      topic: 'CORE PYTHON ENGINEERING',
      bg: 'linear-gradient(145deg, #1d7874, #114c49)',
      notes: 'Used to level up from basic scripts to idiomatic Python — generators, data models, asyncio, and clean architecture for ai.companion and Project Guardian.',
    },
    'ddia': {
      title: 'Designing Data-Intensive Applications',
      author: 'Martin Kleppmann',
      publisher: "O'REILLY",
      topic: 'DATA SYSTEMS & DATABASES',
      bg: 'linear-gradient(145deg, #9e2a2b, #611819)',
      notes: 'Helps me understand how relational databases (MySQL/SQLite), document stores (MongoDB), replication, and scalable data pipelines actually work under the hood.',
    },
    'docker': {
      title: 'Docker Deep Dive',
      author: 'Nigel Poulton',
      publisher: 'DEVOPS SERIES',
      topic: 'CONTAINERS & DEVOPS',
      bg: 'linear-gradient(145deg, #1f66a6, #123e66)',
      notes: 'Practical guide for my DevOps learning path — containerizing Python ML services, multi-stage builds, Docker Compose, and reproducible CI/CD pipelines.',
    },
    'genki': {
      title: 'GENKI I · 初級日本語',
      author: 'Eri Banno, Yoko Ikeda & Yutaka Ohno',
      publisher: 'THE JAPAN TIMES',
      topic: 'JAPANESE & KANJI STUDY',
      bg: 'linear-gradient(145deg, #d96b27, #964513)',
      notes: 'Inspired the Japanese Language & Kanji Academy with AI speech-to-speech voice practice inside my Project Guardian Windows suite.',
    },
    'mongodb': {
      title: 'MongoDB: The Definitive Guide',
      author: 'Shannon Bradshaw, Eoin Brazil & Kristina Chodorow',
      publisher: "O'REILLY",
      topic: 'NOSQL DATABASES',
      bg: 'linear-gradient(145deg, #2b7a4b, #194d2e)',
      notes: 'Part of my dedicated Databases learning track — document schema design, indexing, aggregation pipelines, and integrating MongoDB with Python/Node backends.',
    },
    'modern-cpp': {
      title: 'Effective Modern C++',
      author: 'Scott Meyers',
      publisher: "O'REILLY",
      topic: 'SYSTEMS & C++',
      bg: 'linear-gradient(145deg, #2d4360, #1a283b)',
      notes: 'Sharpening memory safety, move semantics, smart pointers, and algorithmic performance in C++ alongside my B.Tech CSE coursework.',
    },
    'hands-on-ml': {
      title: 'Hands-On Machine Learning with Scikit-Learn & TensorFlow',
      author: 'Aurélien Géron',
      publisher: "O'REILLY",
      topic: 'APPLIED AI / ML',
      bg: 'linear-gradient(145deg, #2c6e50, #1a4532)',
      notes: 'End-to-end applied ML workflows — feature engineering, Scikit-Learn pipelines, TensorFlow neural networks, and model evaluation.',
    },
  };

  const bookModal = document.getElementById('book-modal');
  function openBookModal(key) {
    const b = BOOKS[key];
    if (!b) return;
    document.getElementById('bm-cover').style.background = b.bg;
    document.getElementById('bm-badge').textContent = b.publisher;
    document.getElementById('bm-cover-title').textContent = b.title;
    document.getElementById('bm-cover-author').textContent = b.author;
    document.getElementById('bm-topic').textContent = b.topic;
    document.getElementById('bm-title').textContent = b.title;
    document.getElementById('bm-author-line').textContent = `by ${b.author}`;
    document.getElementById('bm-notes').textContent = b.notes;
    bookModal.classList.remove('hidden');
    playSwitchClick(640);
  }

  document.querySelectorAll('[data-book]').forEach((el) => {
    el.addEventListener('click', () => openBookModal(el.dataset.book));
  });
  document.getElementById('book-modal-close').addEventListener('click', () => bookModal.classList.add('hidden'));
  bookModal.addEventListener('click', (e) => {
    if (e.target === bookModal) bookModal.classList.add('hidden');
  });

  /* ----------------------------- HUD CONTROLS ----------------------------- */
  timeScrubber.addEventListener('input', () => {
    state.autoCycle = false;
    state.syncRealTime = false;
    state.simHour = parseFloat(timeScrubber.value);
    btnAutoCycle.classList.remove('active');
    btnRealTime.classList.remove('active');
  });

  document.querySelectorAll('[data-preset]').forEach((btn) => {
    btn.addEventListener('click', () => {
      state.autoCycle = false;
      state.syncRealTime = false;
      state.lampManualOverride = false;
      state.simHour = parseFloat(btn.dataset.preset);
      btnAutoCycle.classList.remove('active');
      btnRealTime.classList.remove('active');
      playSwitchClick(580);
    });
  });

  btnAutoCycle.addEventListener('click', () => {
    state.autoCycle = !state.autoCycle;
    state.syncRealTime = false;
    state.lampManualOverride = false;
    btnAutoCycle.classList.toggle('active', state.autoCycle);
    btnRealTime.classList.remove('active');
    playSwitchClick(620);
  });

  btnRealTime.addEventListener('click', () => {
    state.syncRealTime = !state.syncRealTime;
    state.autoCycle = false;
    state.lampManualOverride = false;
    btnRealTime.classList.toggle('active', state.syncRealTime);
    btnAutoCycle.classList.remove('active');
    playSwitchClick(620);
  });

  function toggleMonitorZoom(force) {
    state.monitorZoomed = typeof force === 'boolean' ? force : !state.monitorZoomed;
    monitorRig.classList.toggle('zoomed', state.monitorZoomed);
    hudZoomBtn.classList.toggle('active', state.monitorZoomed);
    hudZoomBtn.textContent = state.monitorZoomed ? '✕ Exit Monitor' : '⤢ Monitor OS';
    monitorZoomBtn.textContent = state.monitorZoomed ? '✕' : '⤢';
    playSwitchClick(660);
  }

  monitorZoomBtn.addEventListener('click', () => toggleMonitorZoom());
  hudZoomBtn.addEventListener('click', () => toggleMonitorZoom());
  desktopZoomCta.addEventListener('click', () => toggleMonitorZoom(true));

  hudSoundBtn.addEventListener('click', () => {
    state.soundEnabled = !state.soundEnabled;
    if (state.soundEnabled) ensureAudio();
    hudSoundBtn.textContent = state.soundEnabled ? '🔊 Audio' : '🔇 Audio';
    hudSoundBtn.classList.toggle('active', state.soundEnabled);
    playSwitchClick(740);
  });

  /* ----------------------------- AdityaOS: APP NAVIGATION ----------------------------- */
  const osTabs = document.querySelectorAll('.os-tab');
  const osViews = document.querySelectorAll('.os-view');

  function openApp(appName, subGame) {
    state.activeApp = appName;
    osTabs.forEach((t) => t.classList.toggle('active', t.dataset.app === appName));
    osViews.forEach((v) => v.classList.toggle('active', v.id === `view-${appName}`));
    if (appName === 'games') {
      selectGame(subGame || state.activeGame);
    } else if (appName === 'mllab') {
      startMLTraining();
    } else if (appName === 'terminal') {
      setTimeout(() => document.getElementById('term-input').focus(), 40);
    }
    playSwitchClick(600);
  }

  osTabs.forEach((t) => t.addEventListener('click', () => openApp(t.dataset.app)));
  document.querySelectorAll('.desktop-icon').forEach((icon) => {
    icon.addEventListener('click', () => {
      if (!state.monitorZoomed && (icon.dataset.open === 'games' || icon.dataset.open === 'folder')) {
        toggleMonitorZoom(true);
      }
      openApp(icon.dataset.open, icon.dataset.game);
    });
  });

  /* ----------------------------- AdityaOS: PERSONAL DETAILS FOLDER ----------------------------- */
  const explorerPreview = document.getElementById('explorer-preview');

  function renderFolderFile(fileKey) {
    document.querySelectorAll('.file-item').forEach((f) => f.classList.toggle('active', f.dataset.file === fileKey));

    if (fileKey === 'about') {
      explorerPreview.innerHTML = `<pre>name: Aditya Prakash
handle: aditya-dev06
university: VIT Bhopal University
degree: B.Tech CSE (Data Science Specialization)
location: India

focus_areas:
  - AI / Machine Learning &amp; Autonomous Companions
  - Data Science &amp; Analytics
  - DevOps &amp; Reproducible Automation
  - Prompt Engineering &amp; LLM Orchestration

goal: Building real software in public &amp; seeking impactful AI/ML or Data internships.</pre>`;
    } else if (fileKey === 'projects') {
      explorerPreview.innerHTML = `
        <h3 class="exp-h">SELECTED REPOSITORIES</h3>
        <div class="exp-card"><strong>ai.companion</strong> (Python)<br/>Autonomous living desktop AI companion with live screen vision, knowledge distillation &amp; RL.<br/><a href="https://github.com/aditya-dev06/ai.companion" target="_blank" rel="noopener">github.com/aditya-dev06/ai.companion ↗</a></div>
        <div class="exp-card"><strong>project-gurdian</strong> (Python)<br/>Windows habit &amp; GitHub commit auditor paired with an AI speech-to-speech Japanese &amp; Kanji academy.<br/><a href="https://github.com/aditya-dev06/project-gurdian" target="_blank" rel="noopener">github.com/aditya-dev06/project-gurdian ↗</a></div>
        <div class="exp-card"><strong>VITLIFE</strong> (JavaScript · Python · ★ 2)<br/>All-in-one campus platform for VIT Bhopal: timetable, PYQs, clubs, roadmaps &amp; events.<br/><a href="https://github.com/aditya-dev06/VITLIFE" target="_blank" rel="noopener">github.com/aditya-dev06/VITLIFE ↗</a></div>
        <div class="exp-card"><strong>anime-club</strong> (TypeScript · Live)<br/>Scroll-driven software-rendered 3D event booking site &amp; QR gate scanner.<br/><a href="https://aditya-dev06.github.io/anime-club/" target="_blank" rel="noopener">Live Demo ↗</a> · <a href="https://github.com/aditya-dev06/anime-club" target="_blank" rel="noopener">Source ↗</a></div>`;
    } else if (fileKey === 'learning') {
      explorerPreview.innerHTML = `<pre># Actively Learning &amp; Practicing
# Every item below is part of my ongoing student roadmap:

[Languages &amp; Core — Learning]
  Python · C++ · TypeScript · JavaScript · SQL · Bash

[AI / ML &amp; Data Science — Learning]
  TensorFlow · Scikit-Learn · Pandas · NumPy
  Prompt Engineering · Jupyter

[DevOps &amp; Infrastructure — Learning]
  Docker · Git · GitHub Actions · Linux · CI/CD · VS Code</pre>`;
    } else if (fileKey === 'databases') {
      explorerPreview.innerHTML = `<pre># Databases &amp; Storage (Dedicated Track — Learning)

1. MongoDB  — Document NoSQL collections, indexing &amp; aggregation
2. MySQL    — Relational schema modeling &amp; SQL queries
3. SQLite   — Lightweight embedded storage for Python/DS apps</pre>`;
    } else if (fileKey === 'languages') {
      const bars = state.repoLanguages
        .map(
          (l) => `
          <div class="lang-bar-row">
            <div style="display:flex;justify-content:space-between">
              <span>${l.name}</span><span>${l.pct.toFixed(2)}%</span>
            </div>
            <div class="lang-bar-track">
              <div class="lang-bar-fill" style="width:${Math.max(2, l.pct)}%;background:${l.color}"></div>
            </div>
          </div>`
        )
        .join('');
      explorerPreview.innerHTML = `
        <h3 class="exp-h">LANGUAGES SCANNED ACROSS ALL REPOS (${state.repoLangSource})</h3>
        ${bars}`;
    } else if (fileKey === 'contact') {
      explorerPreview.innerHTML = `
        <h3 class="exp-h">CONNECT WITH ADITYA PRAKASH</h3>
        <div class="exp-card"><strong>Email:</strong> <a href="mailto:adityaorinal@gmail.com">adityaorinal@gmail.com</a></div>
        <div class="exp-card"><strong>LinkedIn:</strong> <a href="https://www.linkedin.com/in/aditya-prakash-36792a375" target="_blank" rel="noopener">linkedin.com/in/aditya-prakash-36792a375 ↗</a></div>
        <div class="exp-card"><strong>GitHub:</strong> <a href="https://github.com/aditya-dev06" target="_blank" rel="noopener">github.com/aditya-dev06 ↗</a></div>`;
    }
  }

  document.querySelectorAll('.file-item').forEach((btn) => {
    btn.addEventListener('click', () => {
      renderFolderFile(btn.dataset.file);
      playSwitchClick(560);
    });
  });
  renderFolderFile('about');

  // Attempt live GitHub API language scan (gracefully retains verified snapshot if rate-limited)
  (async function fetchLiveRepoLanguages() {
    try {
      const res = await fetch('https://api.github.com/users/aditya-dev06/repos?per_page=50');
      if (!res.ok) return;
      const repos = await res.json();
      const own = repos.filter((r) => !r.fork && r.name !== 'aditya-dev06');
      const totals = {};
      await Promise.all(
        own.map(async (r) => {
          const lr = await fetch(r.languages_url);
          if (!lr.ok) return;
          const obj = await lr.json();
          for (const [k, v] of Object.entries(obj)) {
            totals[k] = (totals[k] || 0) + v;
          }
        })
      );
      const sum = Object.values(totals).reduce((a, b) => a + b, 0);
      if (sum > 0) {
        const colors = {
          JavaScript: '#F1E05A', Python: '#3572A5', TypeScript: '#3178C6',
          CSS: '#663399', HTML: '#E34C26', Java: '#B07219', 'C++': '#F34B7D',
          Shell: '#89E051', PowerShell: '#012456',
        };
        state.repoLanguages = Object.entries(totals)
          .sort((a, b) => b[1] - a[1])
          .slice(0, 8)
          .map(([name, bytes]) => ({
            name,
            pct: (bytes / sum) * 100,
            color: colors[name] || '#E8AF5A',
          }));
        state.repoLangSource = 'live GitHub API';
      }
    } catch {
      // Fallback already populated cleanly
    }
  })();

  /* ----------------------------- AdityaOS: PLAYABLE ARCADE GAMES ----------------------------- */
  const gameCanvas = document.getElementById('game-canvas');
  const gCtx = gameCanvas.getContext('2d');
  const gameHud = document.getElementById('game-hud');
  const canvasGameStage = document.getElementById('canvas-game-stage');
  const snakeDpad = document.getElementById('snake-dpad');
  const breakoutHint = document.getElementById('breakout-hint');
  const tttStage = document.getElementById('ttt-stage');
  const tttBoardEl = document.getElementById('ttt-board');
  const tttStatusEl = document.getElementById('ttt-status');
  const tttUnbeatable = document.getElementById('ttt-unbeatable');

  // --- GAME 1: SNAKE ---
  const SNAKE_CELL = 16;
  const SNAKE_COLS = Math.floor(gameCanvas.width / SNAKE_CELL);
  const SNAKE_ROWS = Math.floor(gameCanvas.height / SNAKE_CELL);
  let snake = [];
  let snakeDir = { x: 1, y: 0 };
  let snakeNextDir = { x: 1, y: 0 };
  let snakeFood = { x: 12, y: 6 };
  let snakeScore = 0;
  let snakeBest = Number(localStorage.getItem('aditya_snake_best') || 0);
  let snakeOver = false;
  let snakeAcc = 0;

  function resetSnake() {
    snake = [{ x: 8, y: 6 }, { x: 7, y: 6 }, { x: 6, y: 6 }];
    snakeDir = { x: 1, y: 0 };
    snakeNextDir = { x: 1, y: 0 };
    snakeScore = 0;
    snakeOver = false;
    snakeAcc = 0;
    placeSnakeFood();
    updateGameHud();
  }

  function placeSnakeFood() {
    for (let tries = 0; tries < 80; tries++) {
      const fx = Math.floor(Math.random() * SNAKE_COLS);
      const fy = Math.floor(Math.random() * SNAKE_ROWS);
      if (!snake.some((s) => s.x === fx && s.y === fy)) {
        snakeFood = { x: fx, y: fy };
        return;
      }
    }
  }

  function setSnakeDir(nx, ny) {
    if (snakeDir.x === -nx && snakeDir.y === -ny) return;
    snakeNextDir = { x: nx, y: ny };
  }

  function stepSnake(dt) {
    if (snakeOver) return;
    snakeAcc += dt;
    const stepTime = Math.max(0.068, 0.125 - snakeScore * 0.002);
    if (snakeAcc < stepTime) return;
    snakeAcc = 0;

    snakeDir = snakeNextDir;
    const head = {
      x: (snake[0].x + snakeDir.x + SNAKE_COLS) % SNAKE_COLS,
      y: (snake[0].y + snakeDir.y + SNAKE_ROWS) % SNAKE_ROWS,
    };
    if (snake.some((s) => s.x === head.x && s.y === head.y)) {
      snakeOver = true;
      playSwitchClick(220);
      return;
    }
    snake.unshift(head);
    if (head.x === snakeFood.x && head.y === snakeFood.y) {
      snakeScore += 10;
      if (snakeScore > snakeBest) {
        snakeBest = snakeScore;
        localStorage.setItem('aditya_snake_best', String(snakeBest));
      }
      playSwitchClick(880);
      placeSnakeFood();
      updateGameHud();
    } else {
      snake.pop();
    }
  }

  function drawSnake(nowSec) {
    const W = gameCanvas.width;
    const H = gameCanvas.height;
    gCtx.fillStyle = '#0a0f18';
    gCtx.fillRect(0, 0, W, H);

    // Subtle dot grid
    gCtx.fillStyle = '#182334';
    for (let x = 0; x < SNAKE_COLS; x++) {
      for (let y = 0; y < SNAKE_ROWS; y++) {
        gCtx.fillRect(x * SNAKE_CELL + 7, y * SNAKE_CELL + 7, 1.5, 1.5);
      }
    }

    // Pulsing Golden Apple
    const pulse = 5 + Math.sin(nowSec * 6) * 1.1;
    gCtx.fillStyle = '#e8af5a';
    gCtx.beginPath();
    gCtx.arc(snakeFood.x * SNAKE_CELL + 8, snakeFood.y * SNAKE_CELL + 8, pulse, 0, Math.PI * 2);
    gCtx.fill();

    // Snake segments
    snake.forEach((seg, i) => {
      gCtx.fillStyle = i === 0 ? '#79d494' : i % 2 === 0 ? '#47a368' : '#3b8b58';
      gCtx.fillRect(seg.x * SNAKE_CELL + 1.5, seg.y * SNAKE_CELL + 1.5, SNAKE_CELL - 3, SNAKE_CELL - 3);
    });

    if (snakeOver) {
      gCtx.fillStyle = 'rgba(10, 15, 24, 0.78)';
      gCtx.fillRect(0, 0, W, H);
      gCtx.fillStyle = '#f6c876';
      gCtx.font = 'bold 18px ui-monospace, monospace';
      gCtx.textAlign = 'center';
      gCtx.fillText(`GAME OVER · SCORE ${snakeScore}`, W / 2, H / 2 - 6);
      gCtx.fillStyle = '#a3b3c9';
      gCtx.font = '12px ui-monospace, monospace';
      gCtx.fillText('Press Space or Restart to play again', W / 2, H / 2 + 18);
    }
  }

  // --- GAME 2: BREAKOUT ---
  let brPaddleX = 155;
  const brPaddleW = 70;
  let brBall = { x: 190, y: 185, vx: 155, vy: -165, launched: false };
  let brBricks = [];
  let brScore = 0;
  let brLives = 3;
  let brState = 'playing'; // playing | won | lost
  const keysHeld = { left: false, right: false };

  function resetBreakout() {
    brPaddleX = (gameCanvas.width - brPaddleW) / 2;
    brBall = { x: gameCanvas.width / 2, y: gameCanvas.height - 28, vx: 155, vy: -165, launched: false };
    brScore = 0;
    brLives = 3;
    brState = 'playing';
    brBricks = [];
    const cols = 8;
    const rows = 4;
    const bw = 40;
    const bh = 12;
    const pad = 5;
    const offX = (gameCanvas.width - (cols * (bw + pad) - pad)) / 2;
    const rowCols = ['#d97757', '#e8af5a', '#58a6ff', '#48a868'];
    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        brBricks.push({ x: offX + c * (bw + pad), y: 20 + r * (bh + pad), w: bw, h: bh, alive: true, color: rowCols[r] });
      }
    }
    updateGameHud();
  }

  function stepBreakout(dt) {
    if (brState !== 'playing') return;
    if (keysHeld.left) brPaddleX -= 270 * dt;
    if (keysHeld.right) brPaddleX += 270 * dt;
    brPaddleX = clamp(brPaddleX, 4, gameCanvas.width - brPaddleW - 4);

    if (!brBall.launched) {
      brBall.x = brPaddleX + brPaddleW / 2;
      brBall.y = gameCanvas.height - 26;
      return;
    }

    brBall.x += brBall.vx * dt;
    brBall.y += brBall.vy * dt;

    if (brBall.x < 6 || brBall.x > gameCanvas.width - 6) {
      brBall.vx *= -1;
      brBall.x = clamp(brBall.x, 6, gameCanvas.width - 6);
    }
    if (brBall.y < 6) {
      brBall.vy = Math.abs(brBall.vy);
    }

    // Paddle bounce
    const py = gameCanvas.height - 16;
    if (brBall.vy > 0 && brBall.y >= py - 6 && brBall.y <= py + 6 && brBall.x >= brPaddleX - 4 && brBall.x <= brPaddleX + brPaddleW + 4) {
      const hit = ((brBall.x - (brPaddleX + brPaddleW / 2)) / (brPaddleW / 2));
      brBall.vx = hit * 220;
      brBall.vy = -Math.max(150, Math.abs(brBall.vy) * 1.015);
      playSwitchClick(620);
    }

    // Brick collision
    for (const b of brBricks) {
      if (!b.alive) continue;
      if (brBall.x + 5 > b.x && brBall.x - 5 < b.x + b.w && brBall.y + 5 > b.y && brBall.y - 5 < b.y + b.h) {
        b.alive = false;
        brBall.vy *= -1;
        brScore += 15;
        playSwitchClick(820);
        updateGameHud();
        break;
      }
    }

    if (brBricks.every((b) => !b.alive)) {
      brState = 'won';
    } else if (brBall.y > gameCanvas.height + 10) {
      brLives -= 1;
      playSwitchClick(240);
      if (brLives <= 0) {
        brState = 'lost';
      } else {
        brBall.launched = false;
      }
      updateGameHud();
    }
  }

  function drawBreakout() {
    const W = gameCanvas.width;
    const H = gameCanvas.height;
    gCtx.fillStyle = '#0a0f18';
    gCtx.fillRect(0, 0, W, H);

    for (const b of brBricks) {
      if (!b.alive) continue;
      gCtx.fillStyle = b.color;
      gCtx.fillRect(b.x, b.y, b.w, b.h);
    }

    gCtx.fillStyle = '#e8af5a';
    gCtx.fillRect(brPaddleX, H - 16, brPaddleW, 8);

    gCtx.fillStyle = '#f8fafc';
    gCtx.beginPath();
    gCtx.arc(brBall.x, brBall.y, 5.5, 0, Math.PI * 2);
    gCtx.fill();

    if (!brBall.launched && brState === 'playing') {
      gCtx.fillStyle = '#9bb0c9';
      gCtx.font = '11px ui-monospace, monospace';
      gCtx.textAlign = 'center';
      gCtx.fillText('Click canvas or press Space to launch', W / 2, H / 2 + 24);
    } else if (brState !== 'playing') {
      gCtx.fillStyle = 'rgba(10, 15, 24, 0.78)';
      gCtx.fillRect(0, 0, W, H);
      gCtx.fillStyle = brState === 'won' ? '#79d494' : '#f6c876';
      gCtx.font = 'bold 17px ui-monospace, monospace';
      gCtx.textAlign = 'center';
      gCtx.fillText(brState === 'won' ? `CLEARED! SCORE ${brScore}` : `GAME OVER · SCORE ${brScore}`, W / 2, H / 2);
    }
  }

  gameCanvas.addEventListener('mousemove', (e) => {
    if (state.activeGame !== 'breakout') return;
    const rect = gameCanvas.getBoundingClientRect();
    const scaleX = gameCanvas.width / rect.width;
    brPaddleX = clamp((e.clientX - rect.left) * scaleX - brPaddleW / 2, 4, gameCanvas.width - brPaddleW - 4);
  });

  gameCanvas.addEventListener('click', () => {
    if (state.activeGame === 'breakout' && brState === 'playing') {
      brBall.launched = true;
    } else if (state.activeGame === 'snake' && snakeOver) {
      resetSnake();
    }
  });

  // --- GAME 3: MINIMAX AI TIC-TAC-TOE ---
  let tttCells = Array(9).fill('');
  let tttOver = false;
  let tttWins = 0;
  let tttDraws = 0;
  let tttLosses = 0;
  const WIN_LINES = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],
    [0, 3, 6], [1, 4, 7], [2, 5, 8],
    [0, 4, 8], [2, 4, 6],
  ];

  function checkWinner(board) {
    for (const [a, b, c] of WIN_LINES) {
      if (board[a] && board[a] === board[b] && board[a] === board[c]) return board[a];
    }
    return board.every(Boolean) ? 'D' : null;
  }

  function minimax(board, isMax, depth) {
    const w = checkWinner(board);
    if (w === 'O') return 10 - depth;
    if (w === 'X') return depth - 10;
    if (w === 'D') return 0;

    let best = isMax ? -Infinity : Infinity;
    for (let i = 0; i < 9; i++) {
      if (!board[i]) {
        board[i] = isMax ? 'O' : 'X';
        const score = minimax(board, !isMax, depth + 1);
        board[i] = '';
        best = isMax ? Math.max(best, score) : Math.min(best, score);
      }
    }
    return best;
  }

  function aiMoveTTT() {
    const empty = tttCells.map((v, i) => (v ? -1 : i)).filter((i) => i >= 0);
    if (!empty.length) return;

    let chosen = empty[0];
    if (!tttUnbeatable.checked && Math.random() < 0.45) {
      chosen = empty[Math.floor(Math.random() * empty.length)];
    } else {
      let bestScore = -Infinity;
      for (const idx of empty) {
        tttCells[idx] = 'O';
        const s = minimax(tttCells, false, 0);
        tttCells[idx] = '';
        if (s > bestScore) {
          bestScore = s;
          chosen = idx;
        }
      }
    }
    tttCells[chosen] = 'O';
    playSwitchClick(520);
    renderTTT();
    const res = checkWinner(tttCells);
    if (res) finishTTT(res);
  }

  function finishTTT(res) {
    tttOver = true;
    if (res === 'X') { tttWins++; tttStatusEl.textContent = 'You beat the AI!'; }
    else if (res === 'O') { tttLosses++; tttStatusEl.textContent = 'Minimax AI wins!'; }
    else { tttDraws++; tttStatusEl.textContent = 'Optimal Draw!'; }
    updateGameHud();
  }

  function renderTTT() {
    tttBoardEl.innerHTML = '';
    tttCells.forEach((val, i) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = `ttt-cell ${val.toLowerCase()}`;
      btn.textContent = val;
      btn.addEventListener('click', () => {
        if (tttOver || tttCells[i]) return;
        tttCells[i] = 'X';
        playSwitchClick(720);
        renderTTT();
        const res = checkWinner(tttCells);
        if (res) { finishTTT(res); return; }
        setTimeout(aiMoveTTT, 180);
      });
      tttBoardEl.appendChild(btn);
    });
  }

  function resetTTT() {
    tttCells = Array(9).fill('');
    tttOver = false;
    tttStatusEl.textContent = 'Your turn (X) vs Minimax AI (O)';
    renderTTT();
    updateGameHud();
  }

  function updateGameHud() {
    if (state.activeGame === 'snake') {
      gameHud.textContent = `Score: ${snakeScore} · Best: ${snakeBest}`;
    } else if (state.activeGame === 'breakout') {
      gameHud.textContent = `Score: ${brScore} · Lives: ${'♥'.repeat(Math.max(0, brLives))}`;
    } else {
      gameHud.textContent = `W:${tttWins} D:${tttDraws} L:${tttLosses}`;
    }
  }

  function selectGame(gameName) {
    state.activeGame = gameName;
    document.querySelectorAll('.g-btn').forEach((b) => b.classList.toggle('active', b.dataset.game === gameName));
    canvasGameStage.classList.toggle('hidden', gameName === 'ttt');
    tttStage.classList.toggle('hidden', gameName !== 'ttt');
    snakeDpad.classList.toggle('hidden', gameName !== 'snake');
    breakoutHint.classList.toggle('hidden', gameName !== 'breakout');
    if (gameName === 'snake') resetSnake();
    else if (gameName === 'breakout') resetBreakout();
    else resetTTT();
  }

  document.querySelectorAll('.g-btn').forEach((b) => b.addEventListener('click', () => selectGame(b.dataset.game)));
  document.getElementById('game-restart-btn').addEventListener('click', () => selectGame(state.activeGame));
  snakeDpad.querySelectorAll('[data-dir]').forEach((b) => {
    b.addEventListener('click', () => {
      const d = b.dataset.dir;
      if (d === 'up') setSnakeDir(0, -1);
      else if (d === 'down') setSnakeDir(0, 1);
      else if (d === 'left') setSnakeDir(-1, 0);
      else if (d === 'right') setSnakeDir(1, 0);
    });
  });

  window.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      if (!bookModal.classList.contains('hidden')) bookModal.classList.add('hidden');
      else if (state.monitorZoomed) toggleMonitorZoom(false);
      return;
    }
    if (document.activeElement && document.activeElement.id === 'term-input') return;
    if (state.activeApp !== 'games') return;

    if (state.activeGame === 'snake') {
      if (e.key === 'ArrowUp' || e.key === 'w') { e.preventDefault(); setSnakeDir(0, -1); }
      else if (e.key === 'ArrowDown' || e.key === 's') { e.preventDefault(); setSnakeDir(0, 1); }
      else if (e.key === 'ArrowLeft' || e.key === 'a') { e.preventDefault(); setSnakeDir(-1, 0); }
      else if (e.key === 'ArrowRight' || e.key === 'd') { e.preventDefault(); setSnakeDir(1, 0); }
      else if (e.key === ' ' && snakeOver) { e.preventDefault(); resetSnake(); }
    } else if (state.activeGame === 'breakout') {
      if (e.key === 'ArrowLeft' || e.key === 'a') keysHeld.left = true;
      else if (e.key === 'ArrowRight' || e.key === 'd') keysHeld.right = true;
      else if (e.key === ' ') {
        e.preventDefault();
        if (brState !== 'playing') resetBreakout();
        else brBall.launched = true;
      }
    }
  });

  window.addEventListener('keyup', (e) => {
    if (e.key === 'ArrowLeft' || e.key === 'a') keysHeld.left = false;
    if (e.key === 'ArrowRight' || e.key === 'd') keysHeld.right = false;
  });

  /* ----------------------------- AdityaOS: INTERACTIVE TERMINAL ----------------------------- */
  const termOutput = document.getElementById('term-output');
  const termForm = document.getElementById('term-form');
  const termInput = document.getElementById('term-input');

  function termPrint(text, cls = '') {
    const div = document.createElement('div');
    div.className = `term-line ${cls}`;
    div.textContent = text;
    termOutput.appendChild(div);
    termOutput.scrollTop = termOutput.scrollHeight;
  }

  termPrint('AdityaOS Shell v2.6 — VIT Bhopal CSE (Data Science)', 'accent');
  termPrint("Type 'help' for commands, 'play snake' to launch a game, or 'lamp' to toggle the desk lamp.");

  termForm.addEventListener('submit', (e) => {
    e.preventDefault();
    const raw = termInput.value.trim();
    if (!raw) return;
    termPrint(`aditya@vitb:~$ ${raw}`, 'cmd');
    termInput.value = '';
    const cmd = raw.toLowerCase();

    if (cmd === 'help') {
      termPrint('Commands: whoami | projects | learning | databases | langs | lamp | day | sunset | night | play snake | play breakout | play ttt | clear');
    } else if (cmd === 'whoami') {
      termPrint('Aditya Prakash — B.Tech CSE (Data Science) @ VIT Bhopal · AI/ML · Data Science · DevOps · Prompt Engineering');
    } else if (cmd === 'projects') {
      termPrint('1. ai.companion     — Autonomous desktop AI with live screen vision & RL (Python)');
      termPrint('2. project-gurdian  — Habit/GitHub auditor & AI speech-to-speech Japanese academy (Python)');
      termPrint('3. VITLIFE          — VIT Bhopal campus portal (JS/Python, ★ 2)');
      termPrint('4. anime-club       — Scroll-driven 3D booking site & QR gate scanner (TypeScript)');
    } else if (cmd === 'learning') {
      termPrint('Actively learning: Python, C++, TypeScript, SQL, TensorFlow, Scikit-Learn, Pandas, NumPy, Docker, GitHub Actions, Linux, CI/CD.');
    } else if (cmd === 'databases') {
      termPrint('Databases (Learning): MongoDB · MySQL · SQLite');
    } else if (cmd === 'langs') {
      termPrint(state.repoLanguages.map((l) => `${l.name} ${l.pct.toFixed(1)}%`).join(' | '));
    } else if (cmd === 'lamp') {
      setLamp(!state.lampOn, true);
      termPrint(`Brass desk lamp switched ${state.lampOn ? 'ON' : 'OFF'}.`, 'accent');
    } else if (cmd === 'day') {
      state.autoCycle = false; state.simHour = 9.5; btnAutoCycle.classList.remove('active');
      termPrint('Sky set to Morning (09:30).');
    } else if (cmd === 'sunset') {
      state.autoCycle = false; state.simHour = 18.1; btnAutoCycle.classList.remove('active');
      termPrint('Sky set to Golden Hour Sunset (18:06).');
    } else if (cmd === 'night') {
      state.autoCycle = false; state.simHour = 22.5; btnAutoCycle.classList.remove('active');
      termPrint('Sky set to Rainy Midnight (22:30).');
    } else if (cmd === 'play snake') {
      openApp('games', 'snake');
    } else if (cmd === 'play breakout') {
      openApp('games', 'breakout');
    } else if (cmd === 'play ttt') {
      openApp('games', 'ttt');
    } else if (cmd === 'clear') {
      termOutput.innerHTML = '';
    } else {
      termPrint(`Command not found: '${raw}'. Try 'help'.`);
    }
  });

  /* ----------------------------- AdityaOS: LIVE ML TRAINING LAB ----------------------------- */
  const mlCanvas = document.getElementById('ml-canvas');
  const mlCtx = mlCanvas.getContext('2d');
  const mlLr = document.getElementById('ml-lr');
  const mlLrVal = document.getElementById('ml-lr-val');
  const mlMetrics = document.getElementById('ml-metrics');
  let mlHistory = [];
  let mlEpoch = 0;

  function startMLTraining() {
    mlHistory = [];
    mlEpoch = 0;
  }

  mlLr.addEventListener('input', () => {
    mlLrVal.textContent = (Number(mlLr.value) * 0.01).toFixed(2);
    startMLTraining();
  });
  document.getElementById('ml-train-btn').addEventListener('click', () => {
    startMLTraining();
    playSwitchClick(680);
  });

  function stepAndDrawML(nowSec) {
    const lr = Number(mlLr.value) * 0.01;
    if (mlEpoch < 120) {
      mlEpoch++;
      const decay = Math.exp(-mlEpoch * (0.025 + lr * 0.45));
      const noise = (Math.sin(mlEpoch * 1.9) * 0.02 + Math.cos(mlEpoch * 0.7) * 0.015) * (0.3 + lr * 3);
      const loss = clamp(0.032 + decay * 0.92 + Math.abs(noise) * decay, 0.025, 1.0);
      mlHistory.push(loss);
      mlMetrics.textContent = `Epoch ${mlEpoch}/120 · Loss ${loss.toFixed(3)}`;
    }

    const W = mlCanvas.width;
    const H = mlCanvas.height;
    mlCtx.fillStyle = '#0a0f18';
    mlCtx.fillRect(0, 0, W, H);

    // Axes
    mlCtx.strokeStyle = '#223147';
    mlCtx.lineWidth = 1;
    mlCtx.beginPath();
    mlCtx.moveTo(28, 16);
    mlCtx.lineTo(28, H - 26);
    mlCtx.lineTo(W - 14, H - 26);
    mlCtx.stroke();

    if (mlHistory.length > 1) {
      mlCtx.strokeStyle = '#e8af5a';
      mlCtx.lineWidth = 2;
      mlCtx.beginPath();
      mlHistory.forEach((v, i) => {
        const x = 28 + (i / 119) * (W - 46);
        const y = H - 26 - v * (H - 52);
        if (i === 0) mlCtx.moveTo(x, y);
        else mlCtx.lineTo(x, y);
      });
      mlCtx.stroke();

      // Animated live neural nodes on top right
      const layers = [[W - 108, 38], [W - 108, 66], [W - 68, 30], [W - 68, 52], [W - 68, 74], [W - 30, 52]];
      mlCtx.strokeStyle = 'rgba(105, 166, 232, 0.35)';
      mlCtx.lineWidth = 1;
      for (const a of [0, 1]) for (const b of [2, 3, 4]) {
        mlCtx.beginPath(); mlCtx.moveTo(layers[a][0], layers[a][1]); mlCtx.lineTo(layers[b][0], layers[b][1]); mlCtx.stroke();
      }
      for (const b of [2, 3, 4]) {
        mlCtx.beginPath(); mlCtx.moveTo(layers[b][0], layers[b][1]); mlCtx.lineTo(layers[5][0], layers[5][1]); mlCtx.stroke();
      }
      layers.forEach(([nx, ny], idx) => {
        const glow = 0.5 + 0.5 * Math.sin(nowSec * 4 + idx);
        mlCtx.fillStyle = idx < 2 ? `rgba(97, 175, 239, ${0.5 + glow * 0.5})` : idx < 5 ? `rgba(232, 175, 90, ${0.5 + glow * 0.5})` : '#79d494';
        mlCtx.beginPath();
        mlCtx.arc(nx, ny, 4.5, 0, Math.PI * 2);
        mlCtx.fill();
      });
    }
  }

  /* ----------------------------- URL DEEP-LINK HANDLER ----------------------------- */
  function applyUrlParams() {
    const params = new URLSearchParams(window.location.search);
    const timeParam = (params.get('time') || '').toLowerCase();
    if (timeParam === 'day' || timeParam === 'morning') {
      state.autoCycle = false;
      state.simHour = 9.5;
      btnAutoCycle.classList.remove('active');
    } else if (timeParam === 'sunset' || timeParam === 'evening') {
      state.autoCycle = false;
      state.simHour = 18.1;
      btnAutoCycle.classList.remove('active');
    } else if (timeParam === 'night') {
      state.autoCycle = false;
      state.simHour = 22.5;
      btnAutoCycle.classList.remove('active');
    } else if (timeParam === 'real') {
      state.autoCycle = false;
      state.syncRealTime = true;
      btnAutoCycle.classList.remove('active');
      btnRealTime.classList.add('active');
    }

    const lampParam = (params.get('lamp') || '').toLowerCase();
    if (lampParam === 'off') setLamp(false, true);
    else if (lampParam === 'on') setLamp(true, true);

    const bookParam = params.get('book');
    if (bookParam && BOOKS[bookParam]) {
      openBookModal(bookParam);
    }

    const appParam = (params.get('app') || '').toLowerCase();
    const gameParam = (params.get('game') || '').toLowerCase();
    const fileParam = (params.get('file') || '').toLowerCase();
    const zoomParam = params.get('zoom');

    if (appParam && ['desktop', 'folder', 'games', 'terminal', 'mllab'].includes(appParam)) {
      if (zoomParam !== '0') toggleMonitorZoom(true);
      openApp(appParam, ['snake', 'breakout', 'ttt'].includes(gameParam) ? gameParam : undefined);
      if (appParam === 'folder' && fileParam) {
        renderFolderFile(fileParam);
      }
    } else if (zoomParam === '1') {
      toggleMonitorZoom(true);
    }
  }

  /* ----------------------------- MASTER 60FPS ANIMATION LOOP ----------------------------- */
  resetSnake();
  resetBreakout();
  resetTTT();
  applyUrlParams();

  let lastTs = performance.now();
  function tick(ts) {
    const dt = Math.min(0.05, (ts - lastTs) / 1000);
    lastTs = ts;
    const nowSec = ts / 1000;

    if (state.syncRealTime) {
      const now = new Date();
      state.simHour = now.getHours() + now.getMinutes() / 60 + now.getSeconds() / 3600;
    } else if (state.autoCycle) {
      // Smooth continuous 24h cycle every ~48 seconds
      state.simHour = (state.simHour + dt * 0.5) % 24;
    }

    updateRealClock();
    renderSky(dt, nowSec);
    renderBonsai(nowSec);

    if (state.activeApp === 'games') {
      if (state.activeGame === 'snake') {
        stepSnake(dt);
        drawSnake(nowSec);
      } else if (state.activeGame === 'breakout') {
        stepBreakout(dt);
        drawBreakout();
      }
    } else if (state.activeApp === 'mllab') {
      stepAndDrawML(nowSec);
    }

    requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
})();
