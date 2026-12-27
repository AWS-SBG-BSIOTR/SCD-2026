import { sound } from './audio';
import { SCHEDULE_DATA, type ScheduleItem } from './schedule';
import { mountEndedTiles, type EndedTilesHandle } from './endedTiles';
import { mountEndedConfetti } from './endedConfetti';

export interface MetricCard {
  value: string;
  tag: string;
  desc: string;
}

export interface WhyAttendCard {
  index: string;
  title: string;
  desc: string;
}

export const METRICS_DATA: MetricCard[] = [
  {
    value: '300+',
    tag: '[BUILDERS]',
    desc: 'STUDENT BUILDERS & DEVELOPERS'
  },
  {
    value: '7+',
    tag: '[SPEAKERS]',
    desc: 'KEYNOTES, TECH TALKS & PANEL'
  },
  {
    value: '8+',
    tag: '[DURATION]',
    desc: 'HOURS OF CONTINUOUS IMMERSION'
  }
];

export const WHY_ATTEND_DATA: WhyAttendCard[] = [
  {
    index: '[01 // NETWORKING]',
    title: 'Social Networking & Industry Connects',
    desc: 'Connect directly with working AWS professionals, cloud architects, speakers, and fellow student developers across Pune.'
  },
  {
    index: '[02 // CREDLY BADGE]',
    title: 'Official Credly Badge',
    desc: 'Earn a verifiable digital Credly badge for AWS Student Community Day Pune 2026 — awarded to verified attendees who RSVP on Meetup.'
  },
  {
    index: '[03 // CERTIFICATION]',
    title: 'Attending Certification',
    desc: 'Receive an official digital Certificate of Participation to showcase on LinkedIn, resumes, and portfolios.'
  },
  {
    index: '[04 // HOSPITALITY]',
    title: 'Breakfast & Delicious Lunch',
    desc: 'Complimentary morning breakfast, wholesome conference buffet lunch, and refreshing tea/coffee breaks included.'
  },
  {
    index: '[05 // SWAG KIT]',
    title: 'Exclusive AWS Swag Kits',
    desc: 'Curated AWS Community Day goodies, stickers, and builder swag packs prepared for participating attendees.'
  },
  {
    index: '[06 // LIVE SESSIONS]',
    title: 'Technical Talks & Panel',
    desc: '7 single-track speaker sessions, an industry panel discussion, and live serverless, DevSecOps & GenAI demos.'
  }
];

export class OverviewController {
  private container: HTMLElement;
  private timerInterval: number | null = null;
  private abortController: AbortController = new AbortController();
  // Target: 27 December 2026, 08:00 AM – 04:00 PM IST (UTC+05:30)
  private targetDate: number = new Date('2026-12-27T08:00:00+05:30').getTime();
  private endDate: number = new Date('2026-12-27T16:00:00+05:30').getTime();
  private previewOffsetMs: number = 0;
  private activeMode: 'countdown' | 'live' | 'ended' | null = null;
  private currentSessionId: string | null = null;
  private currentMood: string | null = null;
  private endedTilesHandle: EndedTilesHandle | null = null;
  private endedConfettiCleanup: (() => void) | null = null;

  constructor(container: HTMLElement) {
    this.container = container;
    this.previewOffsetMs = this.resolvePreviewOffsetMs();
    this.render();
    this.startCountdown();
    this.bindEvents();
  }

  private resolvePreviewOffsetMs(): number {
    try {
      const param = new URLSearchParams(window.location.search).get('previewTime')?.trim().toLowerCase();
      if (!param) return 0;
      if (param === 'live') {
        return new Date('2026-12-27T11:18:00+05:30').getTime() - Date.now();
      }
      if (param === 'ended') {
        return new Date('2026-12-27T16:30:00+05:30').getTime() - Date.now();
      }
      const match = param.match(/^(\d{1,2}):(\d{2})$/);
      if (match) {
        const hh = String(Math.min(23, Number(match[1]))).padStart(2, '0');
        const mm = String(Math.min(59, Number(match[2]))).padStart(2, '0');
        return new Date(`2026-12-27T${hh}:${mm}:00+05:30`).getTime() - Date.now();
      }
    } catch {
      return 0;
    }
    return 0;
  }

  private getNowMs(): number {
    return Date.now() + this.previewOffsetMs;
  }

  private parseTimeToMinutes(timeStr: string): number {
    const match = timeStr.trim().match(/^(\d{1,2}):(\d{2})\s*(AM|PM)$/i);
    if (!match) return -1;
    let hours = Number(match[1]);
    const mins = Number(match[2]);
    const period = match[3].toUpperCase();
    if (period === 'PM' && hours !== 12) hours += 12;
    if (period === 'AM' && hours === 12) hours = 0;
    return hours * 60 + mins;
  }

  private getIstParts(nowMs: number): { minutes: number; formattedTime: string } {
    try {
      const d = new Date(nowMs);
      const parts = new Intl.DateTimeFormat('en-US', {
        timeZone: 'Asia/Kolkata',
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit',
        hour12: true
      }).format(d);
      const h24Parts = new Intl.DateTimeFormat('en-CA', {
        timeZone: 'Asia/Kolkata',
        hour: '2-digit',
        minute: '2-digit',
        hourCycle: 'h23'
      }).formatToParts(d);
      const hh = Number(h24Parts.find(p => p.type === 'hour')?.value || 0) % 24;
      const mm = Number(h24Parts.find(p => p.type === 'minute')?.value || 0);
      return { minutes: hh * 60 + mm, formattedTime: `${parts} IST` };
    } catch {
      return { minutes: 0, formattedTime: 'IST' };
    }
  }

  private getActiveSession(nowMinutes: number): ScheduleItem | null {
    for (const item of SCHEDULE_DATA) {
      const start = this.parseTimeToMinutes(item.timeStart);
      const end = this.parseTimeToMinutes(item.timeEnd);
      if (start >= 0 && nowMinutes >= start && nowMinutes < end) {
        return item;
      }
    }
    return null;
  }

  private resolveMood(active: ScheduleItem | null, isDone = false): 'morning' | 'keynote' | 'builder' | 'panel' | 'lunch' | 'quiz' | 'closing' | 'swag' | 'done' {
    if (isDone) return 'done';
    if (!active) return 'builder';
    switch (active.id) {
      case 'slot-01':
      case 'slot-02':
        return 'morning';
      case 'slot-03':
        return 'keynote';
      case 'slot-07':
        return 'panel';
      case 'slot-08':
        return 'lunch';
      case 'slot-10':
        return 'quiz';
      case 'slot-13':
        return 'closing';
      case 'slot-14':
        return 'swag';
      default:
        return 'builder';
    }
  }

  private getSessionTickPercentages(): number[] {
    const startMins = 8 * 60;
    const totalMins = 8 * 60; // 08:00 -> 16:00
    const milestoneIds = ['slot-03', 'slot-07', 'slot-08', 'slot-09', 'slot-13', 'slot-14'];
    return milestoneIds
      .map((id) => SCHEDULE_DATA.find((item) => item.id === id))
      .filter((item): item is ScheduleItem => Boolean(item))
      .map((item) => {
        const mins = this.parseTimeToMinutes(item.timeStart);
        return ((mins - startMins) / totalMins) * 100;
      })
      .filter((pct) => pct > 0 && pct < 100);
  }

  private renderFloatingCloudSvg(mood: 'morning' | 'keynote' | 'builder' | 'panel' | 'lunch' | 'quiz' | 'closing' | 'swag' | 'done'): string {
    const isLunch = mood === 'lunch';
    const isDone = mood === 'done';
    const bodyColor = isLunch ? '#93C5FD' : '#FFFFFF';
    const shadowColor = isLunch ? '#60A5FA' : '#CDC3AF';
    const rimColor = isLunch ? '#3B82F6' : '#8D897F';

    const eyes = isLunch
      ? `<rect x="7" y="12" width="2" height="1" fill="#1E3A8A" />
         <rect x="12" y="12" width="2" height="1" fill="#1E3A8A" />`
      : `<rect x="7" y="11" width="1" height="2" fill="#0d0f12" />
         <rect x="12" y="11" width="1" height="2" fill="#0d0f12" />`;

    const mouth = isLunch
      ? `<rect x="9" y="14" width="2" height="1" fill="#1E3A8A" opacity="0.7" />`
      : `<rect x="9" y="13" width="2" height="1" fill="${isDone ? '#00FF66' : '#FD0B03'}" />`;

    let accessory = '';
    if (mood === 'morning') {
      accessory = `
        <g class="cloud-acc-sun">
          <rect x="15" y="1" width="4" height="4" fill="#FBBF24" />
          <rect x="16" y="0" width="2" height="1" fill="#FF9900" />
          <rect x="19" y="2" width="1" height="2" fill="#FF9900" />
          <rect x="14" y="2" width="1" height="2" fill="#FF9900" />
          <rect x="16" y="5" width="2" height="1" fill="#FF9900" />
        </g>
      `;
    } else if (mood === 'keynote') {
      accessory = `
        <g class="cloud-acc-crown">
          <rect x="7" y="2" width="1" height="1" fill="#FBBF24" />
          <rect x="10" y="1" width="1" height="2" fill="#FBBF24" />
          <rect x="13" y="2" width="1" height="1" fill="#FBBF24" />
          <rect x="7" y="3" width="7" height="2" fill="#FBBF24" />
          <rect x="10" y="3" width="1" height="1" fill="#FD0B03" />
          <rect x="7" y="5" width="7" height="1" fill="#FF9900" />
        </g>
      `;
    } else if (mood === 'panel') {
      accessory = `
        <g class="cloud-acc-chat">
          <rect x="17" y="2" width="8" height="5" fill="#FFFFFF" />
          <rect x="18" y="7" width="2" height="1" fill="#FFFFFF" />
          <rect x="17" y="8" width="1" height="1" fill="#FFFFFF" />
          <rect x="18" y="4" width="1" height="1" fill="#0d0f12" class="chat-dot-1" />
          <rect x="20" y="4" width="1" height="1" fill="#0d0f12" class="chat-dot-2" />
          <rect x="22" y="4" width="1" height="1" fill="#0d0f12" class="chat-dot-3" />
        </g>
      `;
    } else if (mood === 'lunch') {
      accessory = `
        <g class="cloud-acc-zzz">
          <g class="zzz-1">
            <rect x="16" y="5" width="4" height="1" fill="#60A5FA" />
            <rect x="18" y="6" width="1" height="1" fill="#60A5FA" />
            <rect x="17" y="7" width="1" height="1" fill="#60A5FA" />
            <rect x="16" y="8" width="4" height="1" fill="#60A5FA" />
          </g>
          <g class="zzz-2">
            <rect x="21" y="1" width="4" height="1" fill="#93C5FD" />
            <rect x="23" y="2" width="1" height="1" fill="#93C5FD" />
            <rect x="22" y="3" width="1" height="1" fill="#93C5FD" />
            <rect x="21" y="4" width="4" height="1" fill="#93C5FD" />
          </g>
        </g>
      `;
    } else if (mood === 'quiz') {
      accessory = `
        <g class="cloud-acc-quiz">
          <rect x="18" y="1" width="4" height="1" fill="#FD0B03" />
          <rect x="17" y="2" width="1" height="1" fill="#FD0B03" />
          <rect x="21" y="2" width="2" height="2" fill="#FD0B03" />
          <rect x="19" y="4" width="2" height="1" fill="#FD0B03" />
          <rect x="19" y="5" width="2" height="1" fill="#FD0B03" />
          <rect x="19" y="7" width="2" height="2" fill="#FBBF24" />
          <rect x="24" y="3" width="1" height="1" fill="#FBBF24" />
          <rect x="15" y="3" width="1" height="1" fill="#FBBF24" />
        </g>
      `;
    } else if (mood === 'closing') {
      accessory = `
        <g class="cloud-acc-confetti">
          <rect x="1" y="2" width="2" height="2" fill="#FD0B03" class="cf-1" />
          <rect x="5" y="0" width="1" height="2" fill="#FBBF24" class="cf-2" />
          <rect x="14" y="1" width="2" height="1" fill="#00FF66" class="cf-3" />
          <rect x="19" y="3" width="2" height="2" fill="#FBBF24" class="cf-1" />
          <rect x="22" y="6" width="1" height="2" fill="#FD0B03" class="cf-2" />
          <rect x="0" y="6" width="1" height="1" fill="#FFFFFF" class="cf-3" />
        </g>
      `;
    } else if (mood === 'swag') {
      accessory = `
        <g class="cloud-acc-swag">
          <!-- Bag handles -->
          <rect x="22" y="3" width="1" height="2" fill="#ECE6D8" />
          <rect x="26" y="3" width="1" height="2" fill="#ECE6D8" />
          <rect x="23" y="2" width="3" height="1" fill="#ECE6D8" />
          <!-- White tote bag body -->
          <rect x="19" y="5" width="11" height="10" fill="#FFFFFF" />
          <rect x="19" y="15" width="11" height="1" fill="#CDC3AF" />
          <!-- Exact 9x9 AWS SBG purple logo (#A855F7) scaled cleanly inside white bag -->
          <svg x="22.25" y="7.75" width="4.5" height="4.5" viewBox="0 0 9 9" shape-rendering="crispEdges">
            <rect x="2" y="0" width="1" height="1" fill="#A855F7" />
            <rect x="4" y="0" width="1" height="1" fill="#A855F7" />
            <rect x="6" y="0" width="1" height="1" fill="#A855F7" />
            <rect x="2" y="1" width="5" height="1" fill="#A855F7" />
            <rect x="0" y="2" width="2" height="1" fill="#A855F7" />
            <rect x="7" y="2" width="2" height="1" fill="#A855F7" />
            <rect x="1" y="3" width="1" height="1" fill="#A855F7" />
            <rect x="7" y="3" width="1" height="1" fill="#A855F7" />
            <rect x="0" y="4" width="2" height="1" fill="#A855F7" />
            <rect x="7" y="4" width="2" height="1" fill="#A855F7" />
            <rect x="1" y="5" width="1" height="1" fill="#A855F7" />
            <rect x="7" y="5" width="1" height="1" fill="#A855F7" />
            <rect x="0" y="6" width="2" height="1" fill="#A855F7" />
            <rect x="7" y="6" width="2" height="1" fill="#A855F7" />
            <rect x="2" y="7" width="5" height="1" fill="#A855F7" />
            <rect x="2" y="8" width="1" height="1" fill="#A855F7" />
            <rect x="4" y="8" width="1" height="1" fill="#A855F7" />
            <rect x="6" y="8" width="1" height="1" fill="#A855F7" />
          </svg>
        </g>
      `;
    } else if (mood === 'done') {
      accessory = `
        <g class="cloud-acc-done">
          <rect x="9" y="2" width="2" height="1" fill="#00FF66" />
          <rect x="8" y="3" width="4" height="1" fill="#00FF66" />
          <rect x="9" y="4" width="2" height="1" fill="#00FF66" />
        </g>
      `;
    }

    const vbW = mood === 'swag' ? 31 : 26;
    const svgW = vbW * 2;
    return `
      <svg class="live-cloud-svg mood-${mood}" viewBox="0 0 ${vbW} 17" width="${svgW}" height="34" shape-rendering="crispEdges" aria-hidden="true" focusable="false">
        ${accessory}
        <rect x="7" y="6" width="5" height="1" fill="${bodyColor}" />
        <rect x="5" y="7" width="9" height="1" fill="${bodyColor}" />
        <rect x="4" y="8" width="11" height="1" fill="${bodyColor}" />
        <rect x="3" y="9" width="14" height="1" fill="${bodyColor}" />
        <rect x="2" y="10" width="16" height="4" fill="${bodyColor}" />
        <rect x="3" y="14" width="14" height="1" fill="${shadowColor}" />
        <rect x="4" y="15" width="12" height="1" fill="${rimColor}" opacity="0.45" />
        ${eyes}
        ${mouth}
      </svg>
    `;
  }

  private renderFinishFlagSvg(): string {
    return `
      <svg class="live-finish-flag" viewBox="0 0 10 12" width="16" height="19" shape-rendering="crispEdges" aria-hidden="true" focusable="false">
        <rect x="1" y="0" width="1" height="12" fill="#ECE6D8" />
        <rect x="2" y="0" width="3" height="2" fill="#FFFFFF" />
        <rect x="5" y="0" width="3" height="2" fill="#FD0B03" />
        <rect x="2" y="2" width="3" height="2" fill="#FD0B03" />
        <rect x="5" y="2" width="3" height="2" fill="#FFFFFF" />
        <rect x="2" y="4" width="3" height="2" fill="#FFFFFF" />
        <rect x="5" y="4" width="3" height="2" fill="#FD0B03" />
      </svg>
    `;
  }

  private renderHappyBigCloudSvg(): string {
    return `
      <svg class="ended-happy-cloud-svg" viewBox="0 0 28 20" width="112" height="80" shape-rendering="crispEdges" aria-hidden="true" focusable="false">
        <g class="happy-sparkles">
          <rect x="2" y="2" width="2" height="2" fill="#FD0B03" class="cf-1" />
          <rect x="24" y="1" width="2" height="2" fill="#a855f7" class="cf-2" />
          <rect x="6" y="0" width="1" height="2" fill="#c084fc" class="cf-3" />
          <rect x="20" y="3" width="2" height="1" fill="#FD0B03" class="cf-1" />
          <rect x="0" y="9" width="2" height="1" fill="#a855f7" class="cf-2" />
          <rect x="26" y="8" width="2" height="2" fill="#FD0B03" class="cf-3" />
        </g>
        <rect x="10" y="5" width="7" height="1" fill="#FFFFFF" />
        <rect x="7" y="6" width="13" height="1" fill="#FFFFFF" />
        <rect x="6" y="7" width="15" height="1" fill="#FFFFFF" />
        <rect x="5" y="8" width="17" height="1" fill="#FFFFFF" />
        <rect x="4" y="9" width="19" height="6" fill="#FFFFFF" />
        <rect x="5" y="15" width="17" height="1" fill="#ECE6D8" />
        <rect x="6" y="16" width="15" height="1" fill="#CDC3AF" />
        <!-- Happy curved ^ ^ eyes (no blush) -->
        <rect x="9" y="11" width="1" height="1" fill="#0d0f12" />
        <rect x="10" y="10" width="1" height="1" fill="#0d0f12" />
        <rect x="11" y="11" width="1" height="1" fill="#0d0f12" />
        <rect x="16" y="11" width="1" height="1" fill="#0d0f12" />
        <rect x="17" y="10" width="1" height="1" fill="#0d0f12" />
        <rect x="18" y="11" width="1" height="1" fill="#0d0f12" />
        <!-- Big happy smile -->
        <rect x="11" y="13" width="1" height="1" fill="#FD0B03" />
        <rect x="12" y="14" width="4" height="1" fill="#FD0B03" />
        <rect x="16" y="13" width="1" height="1" fill="#FD0B03" />
      </svg>
    `;
  }

  private renderPanelMarkup(mode: 'countdown' | 'live' | 'ended', nowMs: number): string {
    if (mode === 'live') {
      const { minutes, formattedTime } = this.getIstParts(nowMs);
      const pct = Math.max(0, Math.min(100, ((nowMs - this.targetDate) / (this.endDate - this.targetDate)) * 100));
      const pctRounded = Math.floor(pct);
      const active = this.getActiveSession(minutes);
      const mood = this.resolveMood(active, false);
      const ticksMarkup = this.getSessionTickPercentages()
        .map((t) => `<span class="live-track-tick" style="left: ${t.toFixed(2)}%;"></span>`)
        .join('');
      const nowSummary = active
        ? `${active.timeStart} – ${active.timeEnd} · ${active.title}`
        : 'AWS Student Community Day Pune 2026 — Hall 1';
      const nowSpeaker = active?.speaker ? active.speaker : '';

      return `
        <div class="countdown-panel-top live-panel-top">
          <span class="countdown-label is-live-label">
            <span class="status-pulse-dot is-live-dot"></span> [LIVE NOW // 27 DEC 2026]
          </span>
          <span class="live-meta-right">
            <span id="live-ist-clock">${formattedTime}</span>
            <span class="live-meta-sep">//</span>
            <strong class="live-pct-text" id="live-pct-val">${pctRounded}% COMPLETE</strong>
          </span>
        </div>

        <div class="live-progress-row" aria-label="Event day progress">
          <span class="live-time-edge">08:00 AM</span>
          <div class="live-progress-track-wrap">
            <div class="live-bot-runner mood-wrap-${mood}" id="live-bot-runner" style="left: clamp(26px, ${pct.toFixed(2)}%, calc(100% - ${mood === 'swag' ? 40 : 28}px));">
              ${this.renderFloatingCloudSvg(mood)}
            </div>
            <div class="live-flag-marker">${this.renderFinishFlagSvg()}</div>
            <div class="live-progress-track" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${pctRounded}" id="live-progress-bar-track">
              ${ticksMarkup}
              <div class="live-progress-fill ${mood === 'lunch' ? 'is-lunch' : ''}" id="live-progress-fill" style="width: ${pct.toFixed(2)}%;"></div>
            </div>
          </div>
          <span class="live-time-edge">04:00 PM IST</span>
        </div>

        <div class="live-now-footer">
          <div class="live-now-info">
            <span class="live-now-kicker">NOW //</span>
            <div class="live-now-details">
              <span class="live-now-title" id="live-now-title">${nowSummary}</span>
              ${nowSpeaker ? `<span class="live-now-speaker" id="live-now-speaker">${nowSpeaker}</span>` : `<span class="live-now-speaker" id="live-now-speaker" style="display:none;"></span>`}
            </div>
          </div>
          <a href="#schedule" class="live-schedule-btn">VIEW SCHEDULE -&gt;</a>
        </div>
      `;
    }

    if (mode === 'ended') {
      return `
        <div class="countdown-panel-top">
          <span class="countdown-label is-ended-label">
            <span class="status-pulse-dot is-ended-dot"></span> [EVENT CONCLUDED // 27 DEC 2026]
          </span>
          <span class="countdown-location">SEASONS 24, WAGHOLI, PUNE</span>
        </div>

        <div class="ended-finale-stage">
          <div class="ended-cloud-wrap" id="ended-cloud-anchor">
            <div class="ended-cloud-bump" id="ended-cloud-bump" title="Click the cloud">
              ${this.renderHappyBigCloudSvg()}
            </div>
          </div>
          <div class="ended-headline-big" id="ended-headline-ledge">THANK YOU, PUNE<span class="ended-period">.</span></div>
          <a
            href="https://scd-pune-2026-after-event.vercel.app/"
            target="_blank"
            rel="noopener noreferrer"
            class="ended-hub-btn">
            Explore photos &amp; recap -&gt;
          </a>
        </div>
        <div class="tile-track ended-tile-track" id="tile-track" aria-hidden="true"></div>
      `;
    }

    return `
      <div class="countdown-panel-top">
        <span class="countdown-label">
          <span class="status-pulse-dot"></span> LIVE COUNTDOWN // TARGET: 27 DEC 2026, 08:00 AM IST
        </span>
        <span class="countdown-location">VENUE: SEASONS 24, WAGHOLI, PUNE</span>
      </div>

      <div class="countdown-display-grid">
        <div class="countdown-digit-block">
          <span class="countdown-number" id="countdown-days">--</span>
          <span class="countdown-unit">DAYS</span>
        </div>
        <div class="countdown-sep">:</div>
        <div class="countdown-digit-block">
          <span class="countdown-number" id="countdown-hours">--</span>
          <span class="countdown-unit">HOURS</span>
        </div>
        <div class="countdown-sep">:</div>
        <div class="countdown-digit-block">
          <span class="countdown-number" id="countdown-mins">--</span>
          <span class="countdown-unit">MINUTES</span>
        </div>
        <div class="countdown-sep">:</div>
        <div class="countdown-digit-block">
          <span class="countdown-number" id="countdown-secs">--</span>
          <span class="countdown-unit">SECONDS</span>
        </div>
      </div>
    `;
  }

  private startCountdown(): void {
    if (this.timerInterval !== null) {
      clearInterval(this.timerInterval);
      this.timerInterval = null;
    }

    const update = (): 'countdown' | 'live' | 'ended' => {
      const now = this.getNowMs();
      const mode: 'countdown' | 'live' | 'ended' =
        now < this.targetDate ? 'countdown' : now < this.endDate ? 'live' : 'ended';
      const panel = this.container.querySelector<HTMLElement>('#overview-countdown-panel');

      if (panel && this.activeMode !== mode) {
        this.endedTilesHandle?.destroy();
        this.endedTilesHandle = null;
        this.endedConfettiCleanup?.();
        this.endedConfettiCleanup = null;
        this.activeMode = mode;
        panel.classList.toggle('is-live-mode', mode === 'live');
        panel.classList.toggle('is-ended-mode', mode === 'ended');
        panel.innerHTML = this.renderPanelMarkup(mode, now);
        panel.setAttribute(
          'aria-label',
          mode === 'live'
            ? 'AWS SCD Pune 2026 is live now'
            : mode === 'ended'
              ? 'AWS SCD Pune 2026 has concluded'
              : 'Live Event Countdown to 27 December 2026'
        );
        if (mode === 'live') {
          const { minutes } = this.getIstParts(now);
          const initActive = this.getActiveSession(minutes);
          this.currentSessionId = initActive?.id ?? null;
          this.currentMood = this.resolveMood(initActive, false);
        } else if (mode === 'ended') {
          const trackEl = panel.querySelector<HTMLElement>('#tile-track');
          const headlineEl = panel.querySelector<HTMLElement>('#ended-headline-ledge');
          const cloudEl = panel.querySelector<HTMLElement>('#ended-cloud-bump');
          this.endedConfettiCleanup = mountEndedConfetti(panel);
          if (trackEl) {
            this.endedTilesHandle = mountEndedTiles(panel, trackEl, headlineEl, cloudEl);
          }
        }
      }

      if (mode === 'countdown') {
        const diff = Math.max(0, this.targetDate - now);
        const days = Math.floor(diff / (1000 * 60 * 60 * 24));
        const hours = Math.floor((diff / (1000 * 60 * 60)) % 24);
        const minutes = Math.floor((diff / (1000 * 60)) % 60);
        const seconds = Math.floor((diff / 1000) % 60);

        const daysEl = this.container.querySelector('#countdown-days');
        const hoursEl = this.container.querySelector('#countdown-hours');
        const minsEl = this.container.querySelector('#countdown-mins');
        const secsEl = this.container.querySelector('#countdown-secs');

        if (daysEl) daysEl.textContent = String(days).padStart(2, '0');
        if (hoursEl) hoursEl.textContent = String(hours).padStart(2, '0');
        if (minsEl) minsEl.textContent = String(minutes).padStart(2, '0');
        if (secsEl) secsEl.textContent = String(seconds).padStart(2, '0');
      } else if (mode === 'live') {
        const { minutes, formattedTime } = this.getIstParts(now);
        const pct = Math.max(0, Math.min(100, ((now - this.targetDate) / (this.endDate - this.targetDate)) * 100));
        const pctRounded = Math.floor(pct);

        const clockEl = this.container.querySelector('#live-ist-clock');
        const pctEl = this.container.querySelector('#live-pct-val');
        const fillEl = this.container.querySelector<HTMLElement>('#live-progress-fill');
        const trackEl = this.container.querySelector<HTMLElement>('#live-progress-bar-track');
        const botEl = this.container.querySelector<HTMLElement>('#live-bot-runner');

        const active = this.getActiveSession(minutes);
        const activeId = active?.id ?? null;
        const mood = this.resolveMood(active, false);
        if (clockEl) clockEl.textContent = formattedTime;
        if (pctEl) pctEl.textContent = `${pctRounded}% COMPLETE`;
        if (fillEl) fillEl.style.width = `${pct.toFixed(2)}%`;
        if (botEl) botEl.style.left = `clamp(26px, ${pct.toFixed(2)}%, calc(100% - ${mood === 'swag' ? 40 : 28}px))`;
        if (trackEl) trackEl.setAttribute('aria-valuenow', String(pctRounded));
        if (mood !== this.currentMood) {
          this.currentMood = mood;
          if (botEl) {
            botEl.className = `live-bot-runner mood-wrap-${mood}`;
            botEl.innerHTML = this.renderFloatingCloudSvg(mood);
          }
          if (fillEl) {
            fillEl.classList.toggle('is-lunch', mood === 'lunch');
          }
        }
        if (activeId !== this.currentSessionId) {
          this.currentSessionId = activeId;
          const titleEl = this.container.querySelector('#live-now-title');
          const speakerEl = this.container.querySelector<HTMLElement>('#live-now-speaker');
          if (titleEl) {
            titleEl.textContent = active
              ? `${active.timeStart} – ${active.timeEnd} · ${active.title}`
              : 'AWS Student Community Day Pune 2026 — Hall 1';
          }
          if (speakerEl) {
            if (active?.speaker) {
              speakerEl.textContent = active.speaker;
              speakerEl.style.display = '';
            } else {
              speakerEl.textContent = '';
              speakerEl.style.display = 'none';
            }
          }
        }
      } else if (this.timerInterval !== null) {
        clearInterval(this.timerInterval);
        this.timerInterval = null;
      }

      return mode;
    };

    const initialMode = update();
    if (initialMode !== 'ended') {
      this.timerInterval = window.setInterval(update, 1000);
    }
  }

  private bindEvents(): void {
    this.abortController.abort();
    this.abortController = new AbortController();
    const { signal } = this.abortController;

    const cards = this.container.querySelectorAll('.metric-card, .overview-countdown-panel, .why-attend-card');
    cards.forEach(card => {
      card.addEventListener(
        'mouseenter',
        () => {
          sound.playHover(460, 0.02);
        },
        { signal }
      );
      card.addEventListener(
        'click',
        () => {
          sound.playClick(680, 0.03);
        },
        { signal }
      );
    });

    const ctaBtns = this.container.querySelectorAll('.overview-cta-btn');
    ctaBtns.forEach(btn => {
      btn.addEventListener(
        'mouseenter',
        () => {
          sound.playHover(520, 0.02);
        },
        { signal }
      );
    });
  }

  public destroy(): void {
    this.abortController.abort();
    this.endedTilesHandle?.destroy();
    this.endedTilesHandle = null;
    this.endedConfettiCleanup?.();
    this.endedConfettiCleanup = null;
    if (this.timerInterval !== null) {
      clearInterval(this.timerInterval);
      this.timerInterval = null;
    }
  }

  private render(): void {
    this.container.innerHTML = `
      <div class="overview-inner">
        <!-- Section Metadata Header -->
        <div class="section-meta-header">
          <div class="overview-header-tagline mono">
            <span class="bullet">[*]</span> (01) // EVENT ROADMAP & OVERVIEW
          </div>
          <h2 class="section-headline">BUILT FOR STUDENT BUILDERS.</h2>
          <p class="section-sub">
            Join fellow student developers, cloud architects, and tech leaders at Seasons 24, Wagholi for Pune's premier community-driven cloud conference on 27 December 2026.
          </p>
        </div>

        <!-- Live Monospaced Countdown Terminal (Switches to Live Progress Bar at 08:00 AM IST) -->
        <div class="overview-countdown-panel mono" id="overview-countdown-panel" aria-label="Live Event Countdown to 27 December 2026">
          ${this.renderPanelMarkup('countdown', this.getNowMs())}
        </div>

        <!-- 3 Impact Metrics Cards (High Contrast White Blocks) -->
        <div class="overview-metrics-grid mono" aria-label="Conference Impact Metrics">
          ${METRICS_DATA.map(m => `
            <div class="metric-card">
              <div class="metric-value">${m.value}</div>
              <div class="metric-tag">${m.tag}</div>
              <div class="metric-desc">${m.desc}</div>
            </div>
          `).join('')}
        </div>

        <!-- Why Attend AWS SCD Block -->
        <div class="why-attend-section" aria-label="Why Attend AWS Student Community Day Pune 2026">
          <div class="why-attend-header">
            <div class="why-attend-tag mono">[WHY ATTEND // BUILDER ADVANTAGES]</div>
            <h3 class="why-attend-title">WHY ATTEND AWS SCD PUNE 2026?</h3>
            <p class="why-attend-sub mono">
              Six builder-first advantages waiting for every participant at Seasons 24, Wagholi on 27 December 2026.
            </p>
          </div>

          <div class="why-attend-grid">
            ${WHY_ATTEND_DATA.map(item => `
              <article class="why-attend-card">
                <span class="why-card-index mono">${item.index}</span>
                <h4 class="why-card-title">${item.title}</h4>
                <p class="why-card-desc">${item.desc}</p>
              </article>
            `).join('')}
          </div>
        </div>

        <!-- Quick Section Actions -->
        <div class="overview-actions-row">
          <a href="#schedule" class="btn-brutalist btn-secondary overview-cta-btn">
            EXPLORE SCHEDULE [v]
          </a>
        </div>
      </div>
    `;
  }
}
