<template>
  <!-- HERO -->
  <section class="hero">
    <div class="hero-glow-a"></div>
    <div class="hero-glow-b"></div>
    <div class="hero-stripe"></div>
    <div class="hero-inner">
      <div>
        <div class="hero-badge">
          <div class="badge-dot"></div>
          Robotics Society | IIT Madras BS Degree Program
        </div>
        <h1 class="hero-title">Yantra<br><span class="title-accent">ROBOTICS</span></h1>
        <p class="hero-tagline"><b>Build</b> | <b>Innovate</b> | <b>Automate</b></p>
        <p class="hero-desc">The premier student robotics society of IIT Madras BS. We design, build, and deploy real machines: combat bots, autonomous systems, AI vision platforms, and more.</p>
        <div class="hero-btns">
          <RouterLink to="/projects" class="btn btn-amber">Explore Projects</RouterLink>
          <RouterLink to="/join" class="btn btn-ghost">Apply to Join</RouterLink>
        </div>
      </div>
      <div class="hero-panel">
        <div class="status-card">
          <div class="sc-top">
            <span class="sc-label">Club Overview</span>
            <span class="sc-live"><div class="sc-live-dot"></div>Active | 2026</span>
          </div>
          <div class="sc-stats">
            <div class="sc-stat"><div class="sc-num">1200<sup>+</sup></div><div class="sc-lbl">Members</div></div>
            <div class="sc-stat"><div class="sc-num">40<sup>+</sup></div><div class="sc-lbl">Projects</div></div>
            <div class="sc-stat"><div class="sc-num">20<sup>+</sup></div><div class="sc-lbl">Workshops</div></div>
            <div class="sc-stat"><div class="sc-num">2<sup>+</sup></div><div class="sc-lbl">Competitions</div></div>
          </div>
          <div class="sc-chips">
            <div class="chip"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" width="13" height="13"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M9 9h6v6H9z"/><path d="M9 3v3M15 3v3M9 18v3M15 18v3M3 9h3M18 9h3M3 15h3M18 15h3"/></svg> Embedded</div>
            <div class="chip"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" width="13" height="13"><ellipse cx="12" cy="12" rx="10" ry="6"/><circle cx="12" cy="12" r="3"/></svg> Vision</div>
            <div class="chip"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" width="13" height="13"><circle cx="12" cy="5" r="2"/><circle cx="5" cy="19" r="2"/><circle cx="19" cy="19" r="2"/><path d="M12 7v4M12 11l-5 6M12 11l5 6"/></svg> AI / ML</div>
            <div class="chip"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" width="13" height="13"><circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.22 4.22l2.12 2.12M17.66 17.66l2.12 2.12M2 12h3M19 12h3M4.22 19.78l2.12-2.12M17.66 6.34l2.12-2.12"/></svg> Mechanical</div>
            <div class="chip"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" width="13" height="13"><path d="M5 12.55a11 11 0 0114.08 0"/><path d="M1.42 9a16 16 0 0121.16 0"/><path d="M8.53 16.11a6 6 0 016.95 0"/><circle cx="12" cy="20" r="1" fill="currentColor"/></svg> IoT</div>
          </div>
          <div class="sc-terminal">
            <span class="prompt">yantra@iitm-bs:~$ </span>robot.init()<br>
            <span style="color:var(--amber)">OK</span> sensors.online<br>
            <span style="color:var(--amber)">OK</span> systems.nominal<br>
            <span class="prompt">yantra@iitm-bs:~$ </span><span class="cursor"></span>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- MARQUEE -->
  <div class="marquee-wrap">
    <div class="marquee-track" aria-hidden="true">
      <div class="mi"><div class="mi-dot"></div><span class="mi-hi">ESP32</span> Embedded Systems</div>
      <div class="mi"><div class="mi-dot"></div>Computer <span class="mi-hi">Vision</span></div>
      <div class="mi"><div class="mi-dot"></div><span class="mi-hi">FreeRTOS</span> Real-Time</div>
      <div class="mi"><div class="mi-dot"></div>Autonomous <span class="mi-hi">Navigation</span></div>
      <div class="mi"><div class="mi-dot"></div><span class="mi-hi">ROS2</span> Framework</div>
      <div class="mi"><div class="mi-dot"></div>Deep <span class="mi-hi">Learning</span></div>
      <div class="mi"><div class="mi-dot"></div><span class="mi-hi">SLAM</span> Mapping</div>
      <div class="mi"><div class="mi-dot"></div>Laser <span class="mi-hi">Battle Robots</span></div>
      <div class="mi"><div class="mi-dot"></div><span class="mi-hi">ESP32</span> Embedded Systems</div>
      <div class="mi"><div class="mi-dot"></div>Computer <span class="mi-hi">Vision</span></div>
      <div class="mi"><div class="mi-dot"></div><span class="mi-hi">FreeRTOS</span> Real-Time</div>
      <div class="mi"><div class="mi-dot"></div>Autonomous <span class="mi-hi">Navigation</span></div>
      <div class="mi"><div class="mi-dot"></div><span class="mi-hi">ROS2</span> Framework</div>
      <div class="mi"><div class="mi-dot"></div>Deep <span class="mi-hi">Learning</span></div>
      <div class="mi"><div class="mi-dot"></div><span class="mi-hi">SLAM</span> Mapping</div>
      <div class="mi"><div class="mi-dot"></div>Laser <span class="mi-hi">Battle Robots</span></div>
    </div>
  </div>

  <!-- ABOUT -->
  <section class="section">
    <div class="container">
      <div class="about-grid">
        <div>
          <div class="eyebrow reveal">About Yantra</div>
          <h2 class="sec-title reveal">Engineering <em>the future</em>,<br>setting a benchmark everytime.</h2>
          <div class="about-text reveal">
            <p>Yantra is the Robotics Society of the IIT Madras BS Degree Program: a community of builders, coders, designers, and tinkerers united by one goal: making real things.</p>
            <p>Whether you start with zero experience or you've already built robots, Yantra accelerates your journey through projects, workshops, and competitions.</p>
          </div>
          <div style="margin-top:26px;" class="reveal">
            <RouterLink to="/about" class="btn btn-ghost">About us</RouterLink>
          </div>
        </div>
        <div class="domains reveal">
          <div class="dom">
            <div class="dom-icon">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M9 9h6v6H9z"/><path d="M9 3v3M15 3v3M9 18v3M15 18v3M3 9h3M3 15h3M18 9h3M18 15h3"/></svg>
            </div>
            <div><div class="dom-name">Embedded</div><div class="dom-desc">MCUs, RTOS, PCB</div></div>
          </div>
          <div class="dom">
            <div class="dom-icon">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><ellipse cx="12" cy="12" rx="10" ry="6"/><circle cx="12" cy="12" r="3"/></svg>
            </div>
            <div><div class="dom-name">Vision</div><div class="dom-desc">YOLO, OpenCV</div></div>
          </div>
          <div class="dom">
            <div class="dom-icon">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="5" r="2"/><circle cx="5" cy="19" r="2"/><circle cx="19" cy="19" r="2"/><path d="M12 7v4M12 11l-5 6M12 11l5 6"/></svg>
            </div>
            <div><div class="dom-name">AI / ML</div><div class="dom-desc">RL, planning</div></div>
          </div>
          <div class="dom">
            <div class="dom-icon">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.22 4.22l2.12 2.12M17.66 17.66l2.12 2.12M2 12h3M19 12h3M4.22 19.78l2.12-2.12M17.66 6.34l2.12-2.12"/></svg>
            </div>
            <div><div class="dom-name">Mechanical</div><div class="dom-desc">CAD, 3D print</div></div>
          </div>
          <div class="dom">
            <div class="dom-icon">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M5 12.55a11 11 0 0114.08 0"/><path d="M1.42 9a16 16 0 0121.16 0"/><path d="M8.53 16.11a6 6 0 016.95 0"/><circle cx="12" cy="20" r="1" fill="currentColor"/></svg>
            </div>
            <div><div class="dom-name">IoT</div><div class="dom-desc">MQTT, BLE</div></div>
          </div>
          <div class="dom">
            <div class="dom-icon">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M9 3H5a2 2 0 00-2 2v4m6-6h10a2 2 0 012 2v4M9 3v18m0 0h10a2 2 0 002-2V9M9 21H5a2 2 0 01-2-2V9m0 0h18"/></svg>
            </div>
            <div><div class="dom-name">Research</div><div class="dom-desc">Papers, R&D</div></div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- COLLABORATORS -->
  <section class="section section-alt">
    <div class="container">
      <div style="display:flex;align-items:flex-end;justify-content:space-between;margin-bottom:32px;flex-wrap:wrap;gap:14px;">
        <div>
          <div class="eyebrow reveal">Trusted By Industry Leaders</div>
          <h2 class="sec-title reveal">Our <em>Collaborators</em></h2>
        </div>
        <a href="mailto:yantra@study.iitm.ac.in" class="btn btn-ghost reveal" style="align-self:flex-end;">Become a Partner</a>
      </div>
      <div class="collaborators-grid">
        <div class="collab-card reveal">
          <div class="collab-logo"><img src="/img/inidan_army.png" alt="Indian Army"></div>
          <div class="collab-body">
            <div class="collab-name">Indian Army</div>
            <p class="collab-desc">Defense robotics research and autonomous systems development</p>
            <div class="collab-tags"><span class="t-tag">Defense</span><span class="t-tag">R&D</span></div>
          </div>
        </div>
        <div class="collab-card reveal">
          <div class="collab-logo"><img src="/img/iitk.png" alt="IIT Kanpur"></div>
          <div class="collab-body">
            <div class="collab-name">IIT Kanpur</div>
            <p class="collab-desc">Joint research projects in AI and autonomous navigation systems</p>
            <div class="collab-tags"><span class="t-tag">Research</span><span class="t-tag">AI</span></div>
          </div>
        </div>
        <div class="collab-card reveal">
          <div class="collab-logo"><img src="/img/tech.png" alt="Techkriti"></div>
          <div class="collab-body">
            <div class="collab-name">Techkriti IITK</div>
            <p class="collab-desc">Annual tech festival collaboration for robotics showcase</p>
            <div class="collab-tags"><span class="t-tag">Events</span><span class="t-tag">Showcase</span></div>
          </div>
        </div>
        <div class="collab-card reveal">
          <div class="collab-logo"><img src="/img/para.png" alt="Paradox"></div>
          <div class="collab-body">
            <div class="collab-name">Paradox</div>
            <p class="collab-desc">Robotics Competition and showcase of project.</p>
            <div class="collab-tags"><span class="t-tag">Events</span><span class="t-tag">Competition</span></div>
          </div>
        </div>
        <div class="collab-card reveal">
          <div class="collab-logo"><img src="/img/hive.png" alt="HIVE IITK"></div>
          <div class="collab-body">
            <div class="collab-name">HIVE IITK</div>
            <p class="collab-desc">Research and development</p>
            <div class="collab-tags"><span class="t-tag">Research</span><span class="t-tag">Technology</span></div>
          </div>
        </div>
        <div class="collab-card reveal">
          <div class="collab-logo"><img src="/img/iitm.png" alt="IIT Madras"></div>
          <div class="collab-body">
            <div class="collab-name">IIT Madras</div>
            <p class="collab-desc">Academic partnership for robotics curriculum and research</p>
            <div class="collab-tags"><span class="t-tag">Academic</span><span class="t-tag">Research</span></div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- INTERNSHIPS -->
  <section class="section section-alt">
    <div class="container">
      <div style="display:flex;align-items:flex-end;justify-content:space-between;margin-bottom:32px;flex-wrap:wrap;gap:14px;">
        <div>
          <div class="eyebrow reveal">Career Opportunities</div>
          <h2 class="sec-title reveal">Internships via <em>Yantra</em></h2>
        </div>
      </div>
      <div class="internships-grid">
        <div class="intern-card reveal"><div class="intern-logo"><img src="/img/hive.png" alt="HIVE"></div><div class="intern-body"><div class="intern-name">Ayush Sharma</div><div class="intern-role">AI/ML Programming Intern</div><div class="intern-company">HIVE IITK</div><div class="intern-tags"><span class="t-tag">AI</span><span class="t-tag">ML</span><span class="t-tag">Python</span></div></div></div>
        <div class="intern-card reveal"><div class="intern-logo"><img src="/img/inidan_army.png" alt="Army"></div><div class="intern-body"><div class="intern-name">Vivek Rawat</div><div class="intern-role">Robotics &amp; Electronics Intern</div><div class="intern-company">HIVE IITK and Indian Army</div><div class="intern-tags"><span class="t-tag">Robotics</span><span class="t-tag">Electronics</span></div></div></div>
        <div class="intern-card reveal"><div class="intern-logo"><img src="/img/hive.png" alt="HIVE"></div><div class="intern-body"><div class="intern-name">Aruthra</div><div class="intern-role">Robotics &amp; Electronics Intern</div><div class="intern-company">HIVE IITK</div><div class="intern-tags"><span class="t-tag">Robotics</span><span class="t-tag">Embedded</span></div></div></div>
        <div class="intern-card reveal"><div class="intern-logo"><img src="/img/hive.png" alt="HIVE"></div><div class="intern-body"><div class="intern-name">Ayush Singh</div><div class="intern-role">Electronics Engineering Intern</div><div class="intern-company">HIVE IITK</div><div class="intern-tags"><span class="t-tag">Electronics</span><span class="t-tag">PCB</span></div></div></div>
        <div class="intern-card reveal"><div class="intern-logo"><img src="/img/inidan_army.png" alt="Army"></div><div class="intern-body"><div class="intern-name">Akhilesh Bhagat</div><div class="intern-role">Electronics &amp; AI/ML Intern</div><div class="intern-company">HIVE IITK and Indian Army</div><div class="intern-tags"><span class="t-tag">Electronics</span><span class="t-tag">AI</span><span class="t-tag">ML</span></div></div></div>
        <div class="intern-card reveal"><div class="intern-logo"><img src="/img/hive.png" alt="HIVE"></div><div class="intern-body"><div class="intern-name">Kratika Jain</div><div class="intern-role">Music Technology Intern</div><div class="intern-company">HIVE IITK</div><div class="intern-tags"><span class="t-tag">Music Tech</span><span class="t-tag">HCI</span></div></div></div>
      </div>
    </div>
  </section>

  <!-- CONFERENCE PAPERS -->
  <section class="section">
    <div class="container">
      <div style="display:flex;align-items:flex-end;justify-content:space-between;margin-bottom:32px;flex-wrap:wrap;gap:14px;">
        <div>
          <div class="eyebrow reveal">Research Excellence</div>
          <h2 class="sec-title reveal">Papers in <em>Conferences</em></h2>
        </div>
      </div>
      <div class="papers-grid">
        <div class="paper-card reveal">
          <div class="paper-icon" aria-hidden="true">
            <svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg"><path d="M22 10h26l18 18v36a6 6 0 0 1-6 6H22a6 6 0 0 1-6-6V16a6 6 0 0 1 6-6Z" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><path d="M52 10v18h18" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><path d="M28 40h24" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/><path d="M28 52h18" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/><path d="M28 64h12" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/></svg>
          </div>
          <div class="paper-body">
            <div class="paper-title">Gravitone: Space-Time Sonification Interface</div>
            <div class="paper-authors">Kratika Jain, Allwin Williams, Akhilesh Kumar Bhagat, et al.</div>
            <div class="paper-conference">NIME 2025 (New Interfaces for Musical Expression)</div>
            <div class="paper-meta"><span class="paper-status accepted">Accepted</span><span class="paper-date">2025</span></div>
            <p class="paper-desc">Novel musical instrument using data sonification techniques inspired by space-time mesh models.</p>
            <div class="paper-tags"><span class="t-tag">Music Tech</span><span class="t-tag">Sonification</span><span class="t-tag">HCI</span></div>
            <a href="https://nime.org/proc/nime2025_95/index.html" class="paper-link" target="_blank">View Paper</a>
          </div>
        </div>
        <div class="paper-card reveal">
          <div class="paper-icon" aria-hidden="true">
            <svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg"><path d="M22 10h26l18 18v36a6 6 0 0 1-6 6H22a6 6 0 0 1-6-6V16a6 6 0 0 1 6-6Z" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><path d="M52 10v18h18" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><path d="M28 40h24" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/><path d="M28 52h18" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/><path d="M28 64h12" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/></svg>
          </div>
          <div class="paper-body">
            <div class="paper-title">Swaringz: Haptic Musical Performance System</div>
            <div class="paper-authors">Sumit Kumar, Soubhagya K Dev, Lakshmi Srinath, et al.</div>
            <div class="paper-conference">UIST 2025 (ACM Symposium on User Interface Software)</div>
            <div class="paper-meta"><span class="paper-status accepted">Accepted</span><span class="paper-date">2025</span></div>
            <p class="paper-desc">Ergonomics-based instrument with haptic feedback enhancing intuitive musical interaction.</p>
            <div class="paper-tags"><span class="t-tag">Haptics</span><span class="t-tag">Music</span><span class="t-tag">UIST</span></div>
            <a href="https://dl.acm.org/doi/full/10.1145/3746058.3758455" class="paper-link" target="_blank">View Paper</a>
          </div>
        </div>
        <div class="paper-card reveal">
          <div class="paper-icon" aria-hidden="true">
            <svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg"><path d="M22 10h26l18 18v36a6 6 0 0 1-6 6H22a6 6 0 0 1-6-6V16a6 6 0 0 1 6-6Z" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><path d="M52 10v18h18" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><path d="M28 40h24" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/><path d="M28 52h18" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/><path d="M28 64h12" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/></svg>
          </div>
          <div class="paper-body">
            <div class="paper-title">Assistive HCI Frameworks for Motor-Impaired Users</div>
            <div class="paper-authors">Prakriti Mukherjee, Lakshmi Srinath, Kratika Jain, et al.</div>
            <div class="paper-conference">CHI 2026 (Conference on Human Factors in Computing)</div>
            <div class="paper-meta"><span class="paper-status accepted">Accepted</span><span class="paper-date">2026</span></div>
            <p class="paper-desc">Research on accessible interfaces leveraging eye-gaze, gesture, and adaptive control systems.</p>
            <div class="paper-tags"><span class="t-tag">Accessibility</span><span class="t-tag">HCI</span><span class="t-tag">CHI</span></div>
            <a href="#" class="paper-link">View Paper</a>
          </div>
        </div>
        <div class="paper-card reveal">
          <div class="paper-icon" aria-hidden="true">
            <svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg"><path d="M22 10h26l18 18v36a6 6 0 0 1-6 6H22a6 6 0 0 1-6-6V16a6 6 0 0 1 6-6Z" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><path d="M52 10v18h18" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><path d="M28 40h24" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/><path d="M28 52h18" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/><path d="M28 64h12" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/></svg>
          </div>
          <div class="paper-body">
            <div class="paper-title">GraviTone: A Tangible Musical Interface using Gravity Well</div>
            <div class="paper-authors">Kratika Jain*, Allwin Williams, Akhilesh Kumar Bhagat, Sukanth K, et al.</div>
            <div class="paper-conference">India HCI 2024 (ID 227)</div>
            <div class="paper-meta"><span class="paper-status accepted">Poster</span><span class="paper-date">2024</span></div>
            <p class="paper-desc">Tangible musical interface using gravity well for sound and music creation</p>
            <div class="paper-tags"><span class="t-tag">Music Tech</span><span class="t-tag">Tangible UI</span><span class="t-tag">Gravity</span></div>
            <a href="https://www.2025.indiahci.org/programme_1/posters-demos-artworks" class="paper-link" target="_blank">View Poster</a>
          </div>
        </div>
        <div class="paper-card reveal">
          <div class="paper-icon" aria-hidden="true">
            <svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg"><path d="M22 10h26l18 18v36a6 6 0 0 1-6 6H22a6 6 0 0 1-6-6V16a6 6 0 0 1 6-6Z" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><path d="M52 10v18h18" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><path d="M28 40h24" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/><path d="M28 52h18" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/><path d="M28 64h12" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/></svg>
          </div>
          <div class="paper-body">
            <div class="paper-title">Swarings: Exploring Expressive Freedom through Ring-Based Musical Interaction</div>
            <div class="paper-authors">Sumit Kumar, Soubhagya K Dev*, Lakshmi Srinath, Ashish Kumar, et al.</div>
            <div class="paper-conference">India HCI 2024 (ID 228)</div>
            <div class="paper-meta"><span class="paper-status accepted">Poster</span><span class="paper-date">2024</span></div>
            <p class="paper-desc">Ring-based musical interaction system for expressive musical performance</p>
            <div class="paper-tags"><span class="t-tag">Music</span><span class="t-tag">Wearable</span><span class="t-tag">Ring</span></div>
            <a href="https://www.2025.indiahci.org/programme_1/posters-demos-artworks" class="paper-link" target="_blank">View Poster</a>
          </div>
        </div>
        <div class="paper-card reveal">
          <div class="paper-icon" aria-hidden="true">
            <svg viewBox="0 0 80 80" xmlns="http://www.w3.org/2000/svg"><path d="M22 10h26l18 18v36a6 6 0 0 1-6 6H22a6 6 0 0 1-6-6V16a6 6 0 0 1 6-6Z" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><path d="M52 10v18h18" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><path d="M28 40h24" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/><path d="M28 52h18" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/><path d="M28 64h12" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/></svg>
          </div>
          <div class="paper-body">
            <div class="paper-title">The Tabla Glove: An Accompanist for Musical Training and Exploration</div>
            <div class="paper-authors">Prakriti Mukherjee*, Lakshmi Srinath, Kratika Jain, et al.</div>
            <div class="paper-conference">India HCI 2024 (ID 229)</div>
            <div class="paper-meta"><span class="paper-status accepted">Poster</span><span class="paper-date">2024</span></div>
            <p class="paper-desc">Smart glove system for tabla training and musical exploration</p>
            <div class="paper-tags"><span class="t-tag">Tabla</span><span class="t-tag">Glove</span><span class="t-tag">Training</span></div>
            <a href="https://www.2025.indiahci.org/programme_1/posters-demos-artworks" class="paper-link" target="_blank">View Poster</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- EVENTS -->
  <section class="section">
    <div class="container">
      <div style="display:flex;align-items:flex-end;justify-content:space-between;margin-bottom:32px;flex-wrap:wrap;gap:14px;">
        <div>
          <div class="eyebrow reveal">What's on</div>
          <h2 class="sec-title reveal">Upcoming <em>Events</em></h2>
        </div>
        <RouterLink to="/events" class="btn btn-ghost reveal" style="align-self:flex-end;">All events</RouterLink>
      </div>
      <RoboticsLoader v-if="upcomingLoading" compact label="Loading upcoming events" />
      <StatusBadge v-else-if="upcomingError" tone="error" :label="upcomingError" />
      <EmptyState v-else-if="!upcomingEvents.length" title="No events on the radar" message="Check back soon for upcoming Yantra sessions." />
      <div v-else class="events-stack">
        <div v-for="event in upcomingEvents" :key="event.id" class="ev reveal">
          <div class="ev-cal"><div class="ev-day">{{ eventDatePart(event.date, { day: 'numeric' }) }}</div><div class="ev-mo">{{ eventDatePart(event.date, { month: 'short' }) }}</div></div>
          <div><div class="ev-type">{{ event.category || 'Event' }} <span v-if="eventPhaseFor(event) === 'live'" class="event-live-label">LIVE</span></div><div class="ev-name">{{ event.title }}</div><div class="ev-info">{{ event.location }} <span v-if="event.description">| {{ event.description }}</span></div></div>
          <a v-if="event.registration_url" :href="event.registration_url" target="_blank" rel="noopener" class="btn btn-amber" style="font-size:0.62rem;padding:9px 16px;white-space:nowrap;">Register</a>
          <RouterLink v-else to="/events" class="btn btn-ghost" style="font-size:0.62rem;padding:9px 16px;white-space:nowrap;">Details</RouterLink>
        </div>
        <p v-if="!upcomingEvents.length" class="ev-info">No upcoming events announced. Check back soon.</p>
      </div>
    </div>
  </section>

  <!-- JOIN CTA -->
  <section class="section section-alt">
    <div class="container">
      <div class="cta-box reveal">
        <div class="cta-glow"></div>
        <h2 class="cta-title">Ready to <span>build</span> something real?</h2>
        <p class="cta-desc">No experience needed, just curiosity. Join Yantra and work on projects that actually ship, compete, and teach you more than any textbook can.</p>
        <div class="cta-btns">
          <RouterLink to="/join" class="btn btn-amber" style="padding:13px 30px;font-size:0.76rem;">Apply Now</RouterLink>
          <RouterLink to="/contact" class="btn btn-ghost" style="padding:13px 30px;font-size:0.76rem;">Get in Touch</RouterLink>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { RouterLink } from 'vue-router'
import { useScrollReveal } from '../composables/useScrollReveal.js'
import { computed, onMounted, onUnmounted, ref } from 'vue'
import apiClient from '../services/api'
import { compareEventDates, eventInstant, eventPhase } from '../services/eventTime'
import RoboticsLoader from '../components/RoboticsLoader.vue'
import StatusBadge from '../components/StatusBadge.vue'
import EmptyState from '../components/EmptyState.vue'
useScrollReveal()
const allEvents = ref([])
const upcomingLoading = ref(true)
const upcomingError = ref('')
const clockNow = ref(Date.now())
let eventClockTimer
const eventPhaseFor = (event) => eventPhase(event, clockNow.value)
const upcomingEvents = computed(() => allEvents.value
  .filter((event) => eventPhaseFor(event) !== 'past')
  .sort(compareEventDates)
  .slice(0, 3))
const eventDatePart = (value, options) => eventInstant(value).toLocaleString('en-IN', { ...options, timeZone: 'Asia/Kolkata' })
onMounted(async () => {
  eventClockTimer = setInterval(() => { clockNow.value = Date.now() }, 15000)
  try {
    const { data } = await apiClient.get('/events')
    allEvents.value = data
  } catch (error) { upcomingError.value = error.response?.data?.error || 'Upcoming events could not be loaded.' }
  finally { upcomingLoading.value = false }
})
onUnmounted(() => clearInterval(eventClockTimer))
</script>
