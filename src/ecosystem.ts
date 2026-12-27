import { sound } from './audio';

export interface SponsorPartnerItem {
  id: string;
  name: string;
  category: 'SPONSOR' | 'TICKETING_PARTNER' | 'COMMUNITY_PARTNER';
  tier: string;
  logoUrl: string;
  websiteUrl?: string;
}

export interface FAQEntry {
  id: string;
  category: 'REGISTRATION' | 'LOGISTICS' | 'TECHNICAL' | 'GENERAL';
  question: string;
  answer: string;
}

export const OFFICIAL_SPONSORS: SponsorPartnerItem[] = [
  {
    id: 'sp-aws',
    name: 'Amazon Web Services',
    category: 'SPONSOR',
    tier: 'TITLE SPONSOR',
    logoUrl: './logos/aws-full.svg',
    websiteUrl: 'https://aws.amazon.com/'
  }
];

export const TICKETING_PARTNERS: SponsorPartnerItem[] = [
  {
    id: 'tp-konfhub',
    name: 'KonfHub',
    category: 'TICKETING_PARTNER',
    tier: 'TICKETING PARTNER',
    logoUrl: './logos/konfhub-logo.svg',
    websiteUrl: 'https://konfhub.com/aws-student-community-day-pune-2026'
  }
];

export const COMMUNITY_PARTNERS: SponsorPartnerItem[] = [
  {
    id: 'cp-awsug',
    name: 'AWS User Group Pune',
    category: 'COMMUNITY_PARTNER',
    tier: 'COMMUNITY PARTNER',
    logoUrl: './logos/aws-ug-pune.png'
  },
  {
    id: 'cp-genxcode',
    name: 'GenxCode',
    category: 'COMMUNITY_PARTNER',
    tier: 'COMMUNITY PARTNER',
    logoUrl: './logos/genxcode-logo.png'
  },
  {
    id: 'cp-securityboat',
    name: 'SecurityBoat Community',
    category: 'COMMUNITY_PARTNER',
    tier: 'COMMUNITY PARTNER',
    logoUrl: './logos/securityboat.png'
  }
];

export const FAQ_LIST: FAQEntry[] = [
  {
    id: 'faq-1',
    category: 'REGISTRATION',
    question: 'Does a Meetup RSVP guarantee admission at the gate?',
    answer: 'No. A Meetup RSVP alone does not guarantee entry. You must complete official ticket registration at <a href="https://konfhub.com/aws-student-community-day-pune-2026" target="_blank" rel="noopener noreferrer" class="faq-contact-email"><strong>konfhub.com/aws-student-community-day-pune-2026</strong></a> and bring your confirmed ticket along with a valid college ID or government-issued ID card. Check-in opens at 8:00 AM IST. However, RSVPing on our <a href="https://www.meetup.com/aws-sbg-at-jspm-bsiotr-pune" target="_blank" rel="noopener noreferrer" class="faq-contact-email"><strong>AWS SBG Meetup page</strong></a> is required to receive the official Credly badge.'
  },
  {
    id: 'faq-2',
    category: 'LOGISTICS',
    question: 'Where and when will the conference take place?',
    answer: 'The event takes place on 27 December 2026, 08:00 AM – 04:00 PM IST (check-in opens at 08:00 AM, programme begins at 09:00 AM) at Seasons 24, Wagholi, Pune, Maharashtra. The venue is located along the Pune-Ahmednagar highway, well connected by direct PMT transit, ride shares, and cabs from Pune Railway Station (15 km) and Pune International Airport (11 km).'
  },
  {
    id: 'faq-3',
    category: 'TECHNICAL',
    question: 'Do I need prior AWS cloud experience to attend?',
    answer: 'Not at all. The conference is engineered for builders at all stages—from beginners exploring cloud fundamentals and core architecture, to practitioners looking into modern cloud computing, real-world case studies, and scalable design.'
  },
  {
    id: 'faq-4',
    category: 'LOGISTICS',
    question: 'Will there be food, beverages, and conference swag?',
    answer: 'Yes. All verified attendees receive morning breakfast with coffee/tea, a delicious buffet lunch, and AWS exclusive swags for participating builders.'
  },
  {
    id: 'faq-5',
    category: 'GENERAL',
    question: 'Will attendees receive certificates and Credly badges?',
    answer: 'Yes! All attendees who check in at the venue and complete the post-event feedback survey will receive a digitally verifiable AWS Community Day Pune certificate of participation for LinkedIn and portfolios. The official Credly badge is awarded exclusively to verified attendees who also RSVP on our <a href="https://www.meetup.com/aws-sbg-at-jspm-bsiotr-pune" target="_blank" rel="noopener noreferrer" class="faq-contact-email"><strong>AWS SBG Meetup page</strong></a>.'
  },
  {
    id: 'faq-6',
    category: 'TECHNICAL',
    question: 'Should I bring my laptop and charger?',
    answer: 'Optional. All 7 speaker sessions and the panel discussion can be followed comfortably without a laptop, though bringing one is welcome if you want to follow along with demos or take notes.'
  },
  {
    id: 'faq-7',
    category: 'GENERAL',
    question: 'How can my college or club partner with AWS SCD Pune 2026?',
    answer: 'Student clubs and university technical societies can register as Community Outreach Partners by contacting awssbgbsiotr@gmail.com. Partner campuses receive reserved ticket allocations and community recognitions.'
  }
];

export class EcosystemController {
  private container: HTMLElement;
  private openFaqIds: Set<string> = new Set();
  private activeCategory: string = 'ALL';
  private abortController: AbortController = new AbortController();

  constructor(container: HTMLElement) {
    this.container = container;
    this.render();
  }

  private getFilteredFaqs(): FAQEntry[] {
    return this.activeCategory === 'ALL'
      ? FAQ_LIST
      : FAQ_LIST.filter(f => f.category === this.activeCategory);
  }

  private renderPartnerCard(item: SponsorPartnerItem): string {
    const tierClass = `tier-${item.tier.toLowerCase().replace(/[^a-z]/g, '')}`;
    const inner = `
      <div class="logo-frame">
        <img src="${item.logoUrl}" alt="${item.name}" class="sponsor-logo-img logo-${item.id}" loading="lazy" />
      </div>
      <span class="logo-brand-label mono">${item.name}</span>
    `;

    if (item.websiteUrl) {
      return `
        <a
          href="${item.websiteUrl}"
          target="_blank"
          rel="noopener noreferrer"
          class="sponsor-logo-card ${tierClass} card-${item.id}"
          title="${item.name}">
          ${inner}
        </a>
      `;
    }

    return `
      <div class="sponsor-logo-card ${tierClass} card-${item.id} is-static">
        ${inner}
      </div>
    `;
  }

  private renderFaqItems(filteredFaq: FAQEntry[]): string {
    return filteredFaq
      .map(f => {
        const isOpen = this.openFaqIds.has(f.id);
        return `
          <div class="faq-item ${isOpen ? 'is-open' : ''}" id="faq-item-${f.id}">
            <button
              type="button"
              class="faq-question-btn"
              data-id="${f.id}"
              aria-expanded="${isOpen}"
              aria-controls="faq-answer-${f.id}">
              <div class="q-left">
                <span class="q-prefix">[Q]</span>
                <span class="q-cat">[${f.category}]</span>
                <strong class="q-text">${f.question}</strong>
              </div>
              <span class="q-toggle-marker">${isOpen ? '[-]' : '[+]'}</span>
            </button>

            <div class="faq-answer-drawer" id="faq-answer-${f.id}" ${isOpen ? '' : 'hidden style="display: none;"'}>
              <div class="a-left">
                <span class="a-prefix text-accent">[A]</span>
                <p class="a-text">${f.answer}</p>
              </div>
            </div>
          </div>
        `;
      })
      .join('');
  }

  private render() {
    const categories = ['ALL', 'REGISTRATION', 'LOGISTICS', 'TECHNICAL', 'GENERAL'];
    const filteredFaq = this.getFilteredFaqs();

    this.container.innerHTML = `
      <div class="ecosystem-section-wrapper">
        <div class="section-meta-header">
          <span class="section-tag mono">[AWS SCD 2026] // ECOSYSTEM & PROTOCOLS</span>
          <h2 class="section-headline">Sponsors, Partners & Field Protocols.</h2>
          <p class="section-sub">
            Supported by premier cloud technology leaders and platform partners for AWS Student Community Day 2026.
          </p>
        </div>

        <!-- 1. SPONSORS & TICKETING PARTNER SHOWCASE -->
        <div class="sponsors-showcase-block mono">
          <!-- Tier A: Official Sponsors -->
          <div class="sponsors-subgroup">
            <div class="block-header">
              <span class="header-tag">OFFICIAL SPONSORS</span>
              <span class="header-meta">TITLE · CLOUD</span>
            </div>

            <div class="sponsors-logo-grid sponsors-grid-tier">
              ${OFFICIAL_SPONSORS.map(item => this.renderPartnerCard(item)).join('')}
            </div>
          </div>

          <!-- Divider Between Official Sponsors & Ticketing Partner -->
          <div class="sponsors-tier-divider"></div>

          <!-- Tier B: Ticketing Partner -->
          <div class="sponsors-subgroup">
            <div class="block-header">
              <span class="header-tag">TICKETING PARTNER</span>
              <span class="header-meta">REGISTRATION · PLATFORM</span>
            </div>

            <div class="sponsors-logo-grid sponsors-grid-tier">
              ${TICKETING_PARTNERS.map(item => this.renderPartnerCard(item)).join('')}
            </div>
          </div>

          <!-- Divider Between Ticketing Partner & Community Partners -->
          <div class="sponsors-tier-divider"></div>

          <!-- Tier C: Community Partners -->
          <div class="sponsors-subgroup">
            <div class="block-header">
              <span class="header-tag">COMMUNITY PARTNERS</span>
              <span class="header-meta">ECOSYSTEM · CAMPUS</span>
            </div>

            <div class="sponsors-logo-grid community-grid-tier">
              ${COMMUNITY_PARTNERS.map(item => this.renderPartnerCard(item)).join('')}
            </div>
          </div>

          <!-- Partnership Callout Strip -->
          <div class="sponsors-cta-strip mono">
            <div class="cta-strip-text">
              <span class="cta-strip-title">INTERESTED IN SUPPORTING AWS SCD PUNE 2026?</span>
              <span class="cta-strip-sub">Download our official sponsorship deck or reach out directly to our team.</span>
            </div>
            <a href="./assets/sponsorship-deck.pdf" download="AWS Student Community Day Pune 2026 Sponsorship Brochure.pdf" class="btn-brutalist btn-accent" id="btn-ecosystem-sponsor">
              SPONSOR US ->
            </a>
          </div>
        </div>

        <!-- 2. FAQ TERMINAL ACCORDION -->
        <div class="faq-terminal-block mono">
          <div class="faq-terminal-top">
            <div class="terminal-title">
              <span>ATTENDEE FIELD PROTOCOLS & FAQ</span>
              <span class="terminal-status">[${filteredFaq.length} ENTRIES LOGGED]</span>
            </div>
            
            <div class="faq-category-filters">
              ${categories.map(cat => `
                <button 
                  type="button"
                  class="btn-faq-cat ${this.activeCategory === cat ? 'is-active' : ''}" 
                  data-cat="${cat}"
                  aria-pressed="${this.activeCategory === cat}">
                  ${cat}
                </button>
              `).join('')}
            </div>
          </div>

          <div class="faq-accordion-container">
            ${this.renderFaqItems(filteredFaq)}
          </div>

          <div class="faq-terminal-footer">
            <span>NEED FURTHER CLARIFICATION? CONTACT ORGANIZERS: <a href="mailto:awssbgbsiotr@gmail.com" class="faq-contact-email"><strong>awssbgbsiotr@gmail.com</strong></a></span>
          </div>
        </div>
      </div>
    `;

    this.attachEvents();
  }

  private updateCategoryView() {
    const filteredFaq = this.getFilteredFaqs();
    const statusEl = this.container.querySelector<HTMLElement>('.terminal-status');
    const accordionContainer = this.container.querySelector<HTMLElement>('.faq-accordion-container');
    const catBtns = this.container.querySelectorAll<HTMLButtonElement>('.btn-faq-cat');

    catBtns.forEach(btn => {
      const isCurrent = btn.getAttribute('data-cat') === this.activeCategory;
      btn.classList.toggle('is-active', isCurrent);
      btn.setAttribute('aria-pressed', String(isCurrent));
    });

    if (statusEl) {
      statusEl.textContent = `[${filteredFaq.length} ENTRIES LOGGED]`;
    }

    if (accordionContainer) {
      accordionContainer.innerHTML = this.renderFaqItems(filteredFaq);
    }
  }

  private attachEvents() {
    this.abortController.abort();
    this.abortController = new AbortController();
    const { signal } = this.abortController;

    // Category filters (updates only .faq-accordion-container & header indicators in-place)
    const catBtns = this.container.querySelectorAll<HTMLButtonElement>('.btn-faq-cat');
    catBtns.forEach(btn => {
      btn.addEventListener(
        'click',
        () => {
          const cat = btn.getAttribute('data-cat');
          if (cat && cat !== this.activeCategory) {
            this.activeCategory = cat;
            sound.playClick(680, 0.03);
            this.updateCategoryView();
          }
        },
        { signal }
      );
    });

    const sponsorCtaBtn = this.container.querySelector<HTMLAnchorElement>('#btn-ecosystem-sponsor');
    if (sponsorCtaBtn) {
      sponsorCtaBtn.addEventListener(
        'click',
        () => {
          sound.playClick(800, 0.04);
        },
        { signal }
      );
    }

    // Delegated accordion toggle (updates DOM in-place without wiping Sponsors/DOM)
    const accordionContainer = this.container.querySelector<HTMLElement>('.faq-accordion-container');
    if (accordionContainer) {
      accordionContainer.addEventListener(
        'click',
        (e: MouseEvent) => {
          const btn = (e.target as HTMLElement | null)?.closest<HTMLButtonElement>('.faq-question-btn');
          if (!btn) return;
          const id = btn.getAttribute('data-id');
          if (!id) return;

          const item = btn.closest<HTMLElement>('.faq-item');
          const marker = btn.querySelector<HTMLElement>('.q-toggle-marker');
          const drawer = item?.querySelector<HTMLElement>('.faq-answer-drawer');
          const willOpen = !this.openFaqIds.has(id);

          if (willOpen) {
            this.openFaqIds.add(id);
            sound.playClick(750, 0.03);
          } else {
            this.openFaqIds.delete(id);
            sound.playClick(550, 0.03);
          }

          if (item) item.classList.toggle('is-open', willOpen);
          if (marker) marker.textContent = willOpen ? '[-]' : '[+]';
          btn.setAttribute('aria-expanded', String(willOpen));
          if (drawer) {
            drawer.hidden = !willOpen;
            drawer.style.display = willOpen ? '' : 'none';
          }
        },
        { signal }
      );
    }
  }

  public destroy() {
    this.abortController.abort();
  }
}
