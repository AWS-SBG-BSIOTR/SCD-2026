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
}

export const SESSIONS_DATA: SpeakerSession[] = [
  {
    id: 'spk-01',
    badge: 'SPEAKER 01 // CONFIRMED',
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
    title: 'Tribhuvan Mishra',
    role: 'Forward Deployed Engineer @ Wipro | AWS Golden Jacket',
    topicTitle: 'Software Development 2.0: The AI-DLC Era',
    topicNote: 'Software Development 2.0: The AI-DLC Era',
    meta: '',
    photoUrl: './assets/speakers/tribhuvan-mishra.jpg',
    linkedinUrl: 'https://www.linkedin.com/in/tribhuban4848',
    isRevealed: true
  },
  {
    id: 'spk-04',
    badge: 'SPEAKER 04 // CONFIRMED',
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
  }
];

export class SpeakersController {
  private container: HTMLElement;

  constructor(container: HTMLElement) {
    this.container = container;
    this.render();
  }

  private render() {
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
            <span class="csb-title">[STATUS: LINEUP REVEAL 05 LIVE]</span>
            <span class="csb-sep">//</span>
            <span>5 / 7+ SPEAKERS ANNOUNCED</span>
          </div>
          <div class="csb-right">
            <span class="csb-status-pill csb-pill-live">[DROP 05 LIVE]</span>
          </div>
        </div>

        <!-- Speaker Cards Grid -->
        <div class="speakers-grid speakers-grid-four">
          ${SESSIONS_DATA.map(s => `
            <div class="speaker-card ${s.isRevealed ? 'is-revealed' : ''}" id="card-${s.id}">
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
                <span class="speaker-drop-tag mono">[${s.badge}]</span>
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
                  ${s.meta ? `<span>${s.meta}</span>` : ''}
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
          `).join('')}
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
  }
}
