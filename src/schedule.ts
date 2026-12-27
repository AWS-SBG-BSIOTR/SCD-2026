export interface ScheduleItem {
  id: string;
  timeStart: string;
  timeEnd: string;
  title: string;
  speaker?: string;
  track: string;
  isUpdated?: boolean;
}

export const SCHEDULE_DATA: ScheduleItem[] = [
  {
    id: 'slot-01',
    timeStart: '08:00 AM',
    timeEnd: '09:00 AM',
    title: 'Registration & Breakfast',
    track: 'COMMUNITY'
  },
  {
    id: 'slot-02',
    timeStart: '09:00 AM',
    timeEnd: '09:20 AM',
    title: 'Inauguration & Welcome',
    speaker: 'Core Team & Guests',
    track: 'COMMUNITY'
  },
  {
    id: 'slot-03',
    timeStart: '09:20 AM',
    timeEnd: '09:55 AM',
    title: '01. Opening Keynote — From These Benches to the Cloud: Building Your AI Career with AWS',
    speaker: 'Vishal Alhat',
    track: 'KEYNOTE'
  },
  {
    id: 'slot-04',
    timeStart: '09:55 AM',
    timeEnd: '10:30 AM',
    title: '02. What Separates an AI Developer from an AI Engineer',
    speaker: 'Anand Mehta',
    track: 'TECHNICAL',
    isUpdated: true
  },
  {
    id: 'slot-05',
    timeStart: '10:30 AM',
    timeEnd: '11:05 AM',
    title: '03. Git for Databases on AWS with Amazon Aurora Branching',
    speaker: 'Himanshu Sangshetti',
    track: 'TECHNICAL'
  },
  {
    id: 'slot-06',
    timeStart: '11:05 AM',
    timeEnd: '11:40 AM',
    title: '04. From Single Agent to Multi-Agent Systems: Designing Collaborative AI Workflows on AWS',
    speaker: 'Abhishek Maurya',
    track: 'TECHNICAL'
  },
  {
    id: 'slot-07',
    timeStart: '11:40 AM',
    timeEnd: '12:30 PM',
    title: 'Panel Discussion — The Next Generation of Builders: Skills, Scale & Careers in the AI Era',
    speaker: 'Mayuresh Muluk (Mod) · Sayan Moitra · Sanika Kotgire · Dishant Gandhi · Pranav Metil',
    track: 'PANEL'
  },
  {
    id: 'slot-08',
    timeStart: '12:30 PM',
    timeEnd: '01:30 PM',
    title: 'Lunch & Networking',
    track: 'BREAK'
  },
  {
    id: 'slot-09',
    timeStart: '01:30 PM',
    timeEnd: '01:50 PM',
    title: '05. Agents Without Borders: Build Anywhere, Govern Centrally',
    speaker: 'Dr. Rahul Gaikwad',
    track: 'TECHNICAL'
  },
  {
    id: 'slot-10',
    timeStart: '01:50 PM',
    timeEnd: '02:00 PM',
    title: 'Audience Engagement & Live Quiz',
    track: 'COMMUNITY'
  },
  {
    id: 'slot-11',
    timeStart: '02:00 PM',
    timeEnd: '02:35 PM',
    title: '06. Cloud Architecture and Infrastructure',
    speaker: 'Gangadhar Ure',
    track: 'TECHNICAL'
  },
  {
    id: 'slot-12',
    timeStart: '02:35 PM',
    timeEnd: '03:10 PM',
    title: '07. Beyond Containers: Exploring Docker Sandboxes for AI Agents',
    speaker: 'Shubham Londhe',
    track: 'TECHNICAL'
  },
  {
    id: 'slot-13',
    timeStart: '03:10 PM',
    timeEnd: '03:30 PM',
    title: 'Closing Ceremony & Group Photo',
    speaker: 'All Attendees, Speakers & Core Team',
    track: 'COMMUNITY'
  },
  {
    id: 'slot-14',
    timeStart: '03:30 PM',
    timeEnd: '04:00 PM',
    title: 'Swag Distribution & Wrap-up',
    track: 'COMMUNITY'
  }
];

export class ScheduleController {
  private container: HTMLElement;

  constructor(container: HTMLElement) {
    this.container = container;
    this.render();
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

  private getCurrentIstSlotInfo(): { isEventDay: boolean; nowMinutes: number } {
    try {
      const now = new Date();
      const parts = new Intl.DateTimeFormat('en-CA', {
        timeZone: 'Asia/Kolkata',
        year: 'numeric',
        month: '2-digit',
        day: '2-digit',
        hour: '2-digit',
        minute: '2-digit',
        hourCycle: 'h23'
      }).formatToParts(now);

      const getPart = (type: string) => parts.find(p => p.type === type)?.value || '';
      const dateKey = `${getPart('year')}-${getPart('month')}-${getPart('day')}`;
      const hour = Number(getPart('hour')) % 24;
      const nowMinutes = hour * 60 + Number(getPart('minute'));
      return { isEventDay: dateKey === '2026-12-27', nowMinutes };
    } catch {
      return { isEventDay: false, nowMinutes: -1 };
    }
  }

  private render() {
    const { isEventDay, nowMinutes } = this.getCurrentIstSlotInfo();

    this.container.innerHTML = `
      <div class="schedule-section-wrapper">
        <div class="section-meta-header">
          <span class="section-tag mono">(03) Conference Timeline</span>
          <h2 class="section-headline">08:00 AM to 04:00 PM. Learn Cloud, Build Together.</h2>
          <p class="section-sub">
            A full day dedicated to AWS cloud computing, AI, DevOps, security, and hands-on community learning at Seasons 24, Wagholi, Pune—built for curious developers and cloud builders.
          </p>
        </div>

        <!-- Sleek Horizontal Telemetry Strip -->
        <div class="schedule-telemetry-strip mono">
          <span class="st-item"><strong class="st-lbl">DATE:</strong> 27 DEC 2026</span>
          <span class="st-sep">//</span>
          <span class="st-item"><strong class="st-lbl">CONFERENCE HOURS:</strong> <span class="text-accent">08:00 AM – 04:00 PM IST</span></span>
          <span class="st-sep">//</span>
          <span class="st-item"><strong class="st-lbl">VENUE:</strong> SEASONS 24, WAGHOLI, PUNE</span>
          <span class="st-sep">//</span>
          <span class="st-item"><strong class="st-lbl">FORMAT:</strong> <span class="text-accent">SINGLE TRACK // HALL 1</span></span>
        </div>

        <!-- Simple Brutalist Schedule Ledger -->
        <div class="flightboard-container mono">
          <div class="flightboard-table-header">
            <div class="fb-col fb-col-time">TIMING (IST)</div>
            <div class="fb-col fb-col-title">SESSION</div>
            <div class="fb-col fb-col-track">TRACK</div>
          </div>

          <div class="flightboard-body">
            ${SCHEDULE_DATA.map((item) => {
              const startMins = this.parseTimeToMinutes(item.timeStart);
              const endMins = this.parseTimeToMinutes(item.timeEnd);
              const isLiveNow = isEventDay && startMins >= 0 && nowMinutes >= startMins && nowMinutes < endMins;
              return `
                <article class="flightboard-row ${isLiveNow ? 'is-live-now' : ''}" id="${item.id}" data-slot-id="${item.id}">
                  <div class="fb-row-main">
                    <div class="fb-col-time">
                      <span class="fb-time-range mono">${item.timeStart} — ${item.timeEnd}</span>
                      ${isLiveNow ? '<span class="badge-live-now mono">[● LIVE NOW]</span>' : ''}
                      ${item.isUpdated ? '<span class="badge-updated-slot mono">[UPDATED]</span>' : ''}
                    </div>

                    <div class="fb-col-title">
                      <h3 class="fb-session-heading">${item.title}</h3>
                      ${item.speaker ? `<div class="fb-session-speaker mono">${item.speaker}</div>` : ''}
                    </div>

                    <div class="fb-col-track">
                      <span class="badge-track mono">[${item.track}]</span>
                    </div>
                  </div>
                </article>
              `;
            }).join('')}
          </div>
        </div>
      </div>
    `;
  }

  public destroy() {}
}
