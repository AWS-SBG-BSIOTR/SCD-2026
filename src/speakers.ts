export interface SpeakerSession {
  id: string;
  badge: string;
  title: string;
  role?: string;
  topicTitle?: string;
  topicNote: string;
  track?: string;
  meta: string;
  photoUrl: string;
  linkedinUrl?: string;
  isRevealed?: boolean;
  isKeynote?: boolean;
  isUpdated?: boolean;
}

export interface PanelSeat {
  id: string;
  roleTag: 'MOD' | 'PANEL';
  slotLabel: string;
  name: string;
  role: string;
  speakerId?: string;
  photoUrl?: string;
  linkedinUrl?: string;
  isRevealed: boolean;
}

export const SESSIONS_DATA: SpeakerSession[] = [
  {
    id: 'spk-01',
    badge: 'KEYNOTE 01 // CONFIRMED',
    title: 'Vishal Alhat',
    role: 'Developer Advocate @ AWS | Former AWS Hero',
    topicTitle: 'From These Benches to the Cloud: Building Your AI Career with AWS',
    topicNote: 'From These Benches to the Cloud: Building Your AI Career with AWS',
    meta: '',
    photoUrl: './assets/speakers/vishal-alhat.jpg',
    linkedinUrl: 'https://www.linkedin.com/in/vishalalhat/',
    isRevealed: true,
    isKeynote: true
  },
  {
    id: 'spk-02',
    badge: 'SPEAKER 02 // CONFIRMED',
    title: 'Abhishek Maurya',
    role: 'Senior Cloud Engineer | AWS Community Builder',
    topicTitle: 'From Single Agent to Multi-Agent Systems: Designing Collaborative AI Workflows on AWS',
    topicNote: 'From Single Agent to Multi-Agent Systems: Designing Collaborative AI Workflows on AWS',
    meta: '',
    photoUrl: './assets/speakers/abhishek-maurya.jpg',
    linkedinUrl: 'https://www.linkedin.com/in/abhitnc/',
    isRevealed: true
  },
  {
    id: 'spk-03',
    badge: 'SPEAKER 03 // CONFIRMED',
    title: 'Dr. Rahul Gaikwad',
    role: 'Staff Solution Architect @ HashiCorp | 3x AWS Golden Jacket',
    topicTitle: 'Agents Without Borders: Build Anywhere, Govern Centrally',
    topicNote: 'Agents Without Borders: Build Anywhere, Govern Centrally',
    meta: '',
    photoUrl: './assets/speakers/rahul-gaikwad.jpg',
    linkedinUrl: 'https://www.linkedin.com/in/dr-rahul-gaikwad',
    isRevealed: true
  },
  {
    id: 'spk-04',
    badge: 'SPEAKER 04 // CONFIRMED',
    title: 'Anand Mehta',
    role: 'Founder & CEO @ FinOps AI Stack Advisory | AWS Community Builder',
    topicTitle: 'What Separates an AI Developer from an AI Engineer',
    topicNote: 'What Separates an AI Developer from an AI Engineer',
    meta: '',
    photoUrl: './assets/speakers/anand-mehta.jpg',
    linkedinUrl: 'https://www.linkedin.com/in/anandmehtafinops/',
    isRevealed: true,
    isUpdated: true
  },
  {
    id: 'spk-05',
    badge: 'SPEAKER 05 // CONFIRMED',
    title: 'Himanshu Sangshetti',
    role: 'AI Engineer | AWS Community Builder',
    topicTitle: 'Git for Databases on AWS with Amazon Aurora Branching',
    topicNote: 'Git for Databases on AWS with Amazon Aurora Branching',
    meta: '',
    photoUrl: './assets/speakers/himanshu-sangshetti.jpg',
    linkedinUrl: 'https://www.linkedin.com/in/himanshu-sangshetti/',
    isRevealed: true
  },
  {
    id: 'spk-06',
    badge: 'SPEAKER 06 // CONFIRMED',
    title: 'Gangadhar Ure',
    role: 'DevSecOps Lead @ Wolters Kluwer // Founder, CloudAdhar',
    topicTitle: 'Cloud Architecture and Infrastructure',
    topicNote: 'Cloud Architecture and Infrastructure',
    meta: '',
    photoUrl: './assets/speakers/gangadhar-ure.jpg',
    linkedinUrl: 'https://www.linkedin.com/in/gangadharure',
    isRevealed: true
  },
  {
    id: 'spk-07',
    badge: 'SPEAKER 07 // CONFIRMED',
    title: 'Shubham Londhe',
    role: 'Senior Developer Advocate @ Temporal | Founder, TrainWithShubham',
    topicTitle: 'Beyond Containers: Exploring Docker Sandboxes for AI Agents',
    topicNote: 'Beyond Containers: Exploring Docker Sandboxes for AI Agents',
    meta: '',
    photoUrl: './assets/speakers/shubham-londhe.jpg',
    linkedinUrl: 'https://www.linkedin.com/in/shubhamlondhe1996/',
    isRevealed: true
  }
];

export const PANEL_DATA: {
  kicker: string;
  headline: string;
  statusBadge: string;
  topicTitle: string;
  seats: PanelSeat[];
} = {
  kicker: '// PANEL DISCUSSION',
  headline: 'MEET OUR PANEL.',
  statusBadge: '[11:40 AM – 12:15 PM IST]',
  topicTitle: 'The Next Generation of Builders: Skills, Scale & Careers in the AI Era',
  seats: [
    {
      id: 'panel-mod',
      roleTag: 'MOD',
      slotLabel: 'M',
      name: 'Mayuresh Muluk',
      role: 'SDE @ BNY | Former Cloud Captain @ PICT',
      photoUrl: './assets/panel/mayuresh-muluk.jpg',
      linkedinUrl: 'https://www.linkedin.com/in/mayuresh-muluk/',
      isRevealed: true
    },
    {
      id: 'panel-01',
      roleTag: 'PANEL',
      slotLabel: '01',
      name: 'Sayan Moitra',
      role: 'Lead Platform Engineer @ Mastercard',
      photoUrl: './assets/panel/sayan-moitra.jpg',
      linkedinUrl: 'https://www.linkedin.com/in/sayanmoitra/',
      isRevealed: true
    },
    {
      id: 'panel-02',
      roleTag: 'PANEL',
      slotLabel: '02',
      name: 'Sanika Kotgire',
      role: 'AI & Data Engineer @ ZS',
      photoUrl: './assets/panel/sanika-kotgire.jpg',
      linkedinUrl: 'https://www.linkedin.com/in/sanika-kotgire-69b361234/',
      isRevealed: true
    },
    {
      id: 'panel-03',
      roleTag: 'PANEL',
      slotLabel: '03',
      name: 'Dishant Gandhi',
      role: 'Lead AI Engineer @ Carpe Diem',
      photoUrl: './assets/panel/dishant-gandhi.jpg',
      linkedinUrl: 'https://www.linkedin.com/in/dishant-gandhi/',
      isRevealed: true
    },
    {
      id: 'panel-04',
      roleTag: 'PANEL',
      slotLabel: '04',
      name: 'Pranav Metil',
      role: 'Infra @ Froncort AI',
      photoUrl: './assets/panel/pranav-metil.jpg',
      linkedinUrl: 'https://www.linkedin.com/in/pranav-metil/',
      isRevealed: true
    }
  ]
};

export class SpeakersController {
  private container: HTMLElement;
  private swapObserver: IntersectionObserver | null = null;

  constructor(container: HTMLElement) {
    this.container = container;
    this.render();
  }

  public destroy() {
    this.swapObserver?.disconnect();
    this.swapObserver = null;
  }

  private render() {
    const panelRoleMap = new Map<string, 'MOD' | 'PANEL'>();
    PANEL_DATA.seats.forEach((seat) => {
      if (seat.speakerId) {
        panelRoleMap.set(seat.speakerId, seat.roleTag);
      }
    });

    this.container.innerHTML = `
      <div class="speakers-section-wrapper">
        <div class="section-meta-header">
          <span class="section-tag mono">(02) // FEATURED KEYNOTES & TECHNICAL SESSIONS</span>
          <h2 class="section-headline">MEET THE SPEAKERS.</h2>
          <p class="section-sub">
            Industry practitioners bringing real-world cloud architecture, security, and live engineering demos to Seasons 24, Wagholi on 27 December 2026.
          </p>
        </div>

        <!-- Telemetry Status Strip -->
        <div class="speakers-status-banner mono">
          <div class="csb-left">
            <span class="csb-title">[STATUS: LINEUP REVEAL 07 LIVE]</span>
            <span class="csb-sep">//</span>
            <span>7 / 7+ SPEAKERS ANNOUNCED</span>
          </div>
          <div class="csb-right">
            <span class="csb-status-pill csb-pill-live">[DROP 07 LIVE]</span>
          </div>
        </div>

        <!-- Speaker Cards Grid -->
        <div class="speakers-grid speakers-grid-four">
          ${SESSIONS_DATA.map(s => {
            const panelRole = panelRoleMap.get(s.id);
            return `
            <div class="speaker-card ${s.isRevealed ? 'is-revealed' : ''} ${s.isKeynote ? 'is-keynote' : ''} ${s.isUpdated ? 'is-updated' : ''}" id="card-${s.id}">
              <!-- Framed Speaker Portrait / Avatar Box -->
              <div class="speaker-photo-frame">
                ${s.track ? `<span class="speaker-track-tag mono">[${s.track}]</span>` : ''}
                <img
                  src="${s.photoUrl}"
                  alt="${s.isRevealed ? `${s.title} — ${s.topicTitle || s.topicNote}` : `${s.title} — Topic Releasing Soon`}"
                  class="speaker-photo-img"
                  loading="lazy"
                  data-fallback="./assets/avatars/${s.id.replace('spk-', 'drop-')}.svg?v=4"
                />
              </div>

              <!-- Editorial Content -->
              <div class="speaker-content">
                <div class="speaker-kicker-row">
                  <span class="speaker-drop-tag mono">[${s.badge}]</span>
                  ${s.isKeynote ? `<span class="speaker-keynote-badge mono">KEYNOTE</span>` : ''}
                  ${s.isUpdated ? `<span class="speaker-updated-badge mono">[UPDATED]</span>` : ''}
                </div>
                <h3 class="speaker-title">${s.title}</h3>
                ${s.isRevealed ? `
                  ${s.role ? `<p class="speaker-role mono">${s.role}</p>` : ''}
                  ${s.topicTitle ? `
                    <div class="speaker-topic-box">
                      <span class="speaker-topic-kicker mono">TOPIC //</span>
                      <p class="speaker-topic-name">${s.topicTitle}</p>
                    </div>
                  ` : ''}
                ` : `
                  <p class="speaker-topic-placeholder">${s.topicNote}</p>
                `}

                <div class="speaker-meta-strip mono">
                  ${panelRole
                    ? `<span class="speaker-panel-tag ${panelRole === 'MOD' ? 'is-mod' : ''} mono">[+ ${panelRole}]</span>`
                    : (s.meta ? `<span>${s.meta}</span>` : '')
                  }
                  ${s.linkedinUrl ? `
                    <a
                      href="${s.linkedinUrl}"
                      class="speaker-social-link"
                      target="_blank"
                      rel="noopener noreferrer"
                      aria-label="${s.title} on LinkedIn"
                    >LINKEDIN -></a>
                  ` : ''}
                </div>
              </div>
            </div>
          `;
          }).join('')}
        </div>

        <!-- Meet Our Panel (Concept A — Framed Poster Card) -->
        <div class="panel-section-wrapper" id="panel">
          <div class="panel-header-row">
            <div class="panel-header-left">
              <span class="panel-kicker mono">${PANEL_DATA.kicker}</span>
              <h3 class="panel-headline">${PANEL_DATA.headline}</h3>
            </div>
            <span class="panel-status-pill mono">${PANEL_DATA.statusBadge}</span>
          </div>

          <div class="panel-poster-card">
            <div class="panel-topic-row">
              <span class="panel-topic-kicker mono">TOPIC //</span>
              <p class="panel-topic-title">${PANEL_DATA.topicTitle}</p>
            </div>

            <div class="panel-seats-grid">
              ${PANEL_DATA.seats.map((seat) => {
                const linkedSpeaker = seat.speakerId
                  ? SESSIONS_DATA.find((sp) => sp.id === seat.speakerId)
                  : undefined;
                const displayName = linkedSpeaker ? linkedSpeaker.title : seat.name;
                const displayRole = linkedSpeaker ? (linkedSpeaker.role || seat.role) : seat.role;
                const displayPhoto = linkedSpeaker ? linkedSpeaker.photoUrl : seat.photoUrl;
                const isMod = seat.roleTag === 'MOD';

                return `
                  <div class="panel-seat-card ${isMod ? 'is-mod' : ''} ${seat.isRevealed ? 'is-revealed' : 'is-locked'}" id="${seat.id}">
                    <div class="panel-seat-top">
                      <span class="panel-seat-badge ${isMod ? 'is-mod' : ''} mono">[${seat.roleTag}]</span>
                      ${seat.isRevealed ? '' : `<span class="panel-seat-lock mono">[TBD]</span>`}
                    </div>

                    <div class="panel-seat-body">
                      <div class="panel-seat-avatar ${seat.isRevealed && displayPhoto ? '' : 'is-placeholder'}">
                        ${seat.isRevealed && displayPhoto
                          ? `<img src="${displayPhoto}" alt="${displayName}" class="panel-seat-img" loading="lazy" />`
                          : `<span class="panel-seat-monogram mono">[${seat.slotLabel}]</span>`
                        }
                      </div>
                      <div class="panel-seat-info">
                        <div class="panel-seat-name">${displayName}</div>
                        <div class="panel-seat-role mono">${displayRole}</div>
                      </div>
                    </div>

                    <div class="panel-seat-footer">
                      ${seat.speakerId
                        ? `<button type="button" class="panel-seat-action mono" data-jump-speaker="${seat.speakerId}">UP ^</button>`
                        : seat.isRevealed && seat.linkedinUrl
                          ? `<a href="${seat.linkedinUrl}" class="panel-seat-action mono" target="_blank" rel="noopener noreferrer" aria-label="${displayName} on LinkedIn">LINKEDIN -></a>`
                          : seat.isRevealed
                            ? `<span class="panel-seat-action is-idle mono">[CONFIRMED]</span>`
                            : `<span class="panel-seat-action is-idle mono">[ANNOUNCING SOON]</span>`
                      }
                    </div>
                  </div>
                `;
              }).join('')}
            </div>
          </div>
        </div>
      </div>
    `;

    this.container.querySelectorAll<HTMLImageElement>('img[data-fallback]').forEach((img) => {
      img.addEventListener('error', () => {
        const fallback = img.dataset.fallback;
        if (fallback && img.getAttribute('src') !== fallback) {
          img.src = fallback;
        }
      }, { once: true });
    });

    this.container.querySelectorAll<HTMLButtonElement>('[data-jump-speaker]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const speakerId = btn.dataset.jumpSpeaker;
        if (!speakerId) return;
        const target = this.container.querySelector<HTMLElement>(`#card-${speakerId}`);
        if (!target) return;
        target.scrollIntoView({ behavior: 'smooth', block: 'center' });
        target.classList.remove('is-highlighted');
        void target.offsetWidth;
        target.classList.add('is-highlighted');
        window.setTimeout(() => target.classList.remove('is-highlighted'), 1600);
      });
    });

    // One-time brutalist flip/slide-in animation for swapped speaker card
    const updatedCards = this.container.querySelectorAll<HTMLElement>('.speaker-card.is-updated');
    if (updatedCards.length > 0) {
      if (typeof IntersectionObserver !== 'undefined') {
        this.swapObserver?.disconnect();
        this.swapObserver = new IntersectionObserver(
          (entries) => {
            for (const entry of entries) {
              if (entry.isIntersecting) {
                const card = entry.target as HTMLElement;
                card.classList.add('is-swap-in');
                this.swapObserver?.unobserve(card);
              }
            }
          },
          { threshold: 0.2 }
        );
        updatedCards.forEach((card) => this.swapObserver?.observe(card));
      } else {
        updatedCards.forEach((card) => card.classList.add('is-swap-in'));
      }
    }
  }
}
