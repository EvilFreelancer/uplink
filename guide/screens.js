// Editorial reconstructions. The original, unaltered capture stays in each figure.
(() => {
  const english = document.documentElement.lang === 'en';
  const assets = new URL('.', document.currentScript.src);
  const ui = english ? {
    map: 'Network map', outbreak: 'Network status on 27 May',
    diagram: 'Reconstruction', screenshot: 'In-game screenshot', open: 'Open PNG ↗',
    show: 'Show screenshot', back: 'Show reconstruction',
    help: 'Reconstructions enlarge key fields and email excerpts. Select "Show screenshot" to compare them with the game, or "Open PNG" for the full image.'
  } : {
    map: 'Карта сети', outbreak: 'Состояние сети 27 мая',
    diagram: 'Реконструкция', screenshot: 'Игровой кадр', open: 'Открыть PNG ↗',
    show: 'Показать снимок', back: 'Вернуть схему',
    help: 'В реконструкциях крупнее показаны ключевые поля и фрагменты писем. Для сравнения нажмите "Показать снимок". Полный кадр доступен по ссылке "Открыть PNG".'
  };
  const row = (key, value, style = '') => `<div class="pair ${style}"><span>${key}</span><b>${value}</b></div>`;
  const panel = (title, body) => `<div class="window"><div class="win-title">${title}</div>${body}</div>`;
  const pair = (left, right) => `<div class="twin">${left}${right}</div>`;
  const note = text => `<div class="message">${text}</div>`;
  const heading = title => `<div class="screen-title">${title}</div>`;
  const tiles = names => `<div class="tiles">${names.map(n => `<span>${n}</span>`).join('')}</div>`;
  const map = (type, label) => `<div class="map"><img src="${new URL(type + '.svg', assets)}" width="720" height="380" alt="${label}"></div>`;
  const headingBar = (date, label) => `<div class="monitor"><span>${date}</span><span>${label}</span><span>◀ &nbsp;▸ &nbsp;▸▸</span></div>`;
  const list = names => `<div class="services">${names.map(n => `<div>${n}</div>`).join('')}</div>`;
  const finance = amount => panel('Financial', heading(`Balance · ${amount} credits`) + row('AccNo &nbsp; / &nbsp; Bank','Balance') + row('1222878 &nbsp; / &nbsp; 787.15.241.230', `${amount}c`, 'chosen'));
  const status = rank => panel('Status', heading('Ratings') + row('Uplink',rank) + row('Neuromancer','Neutral') + row('Criminal','None'));
  const ranking = april => headingBar(april ? '12 April 2010' : '24 March 2010', 'Uplink') + panel('Agent rankings',
    row('1 · Moondawgy', april ? 'Deceased' : 'Active', april ? 'warn' : 'good') +
    row('2 · AxMurderer','Active') + row('3 · Maniak','Active') + row('4 · JubJub','Active') +
    '<div class="omitted">···</div>' + row(`${april ? 105 : 99} · WideTest`, 'Active', 'chosen'));
  const bbs = unlocked => panel('Bulletin board', row('Date','Subject') +
    row('Unknown','Encrypted [Insufficient Uplink Rating]','dim') +
    (unlocked ? row('24-3-2010','Break into a rival computer system and sabotage files','chosen') : '') +
    row('Unknown','Encrypted [Insufficient Uplink Rating]','dim') + note('You do not have a sufficient Uplink Rating to view this message.') + tiles(['Accept','Contact','Exit BBS']));
  const news = (date, subject, body) => panel('News Server', row(date,subject,'chosen') + note(body));
  const inbox = (date, sender, subject, text) => panel('Email', row('From',sender) + row('Date',date) + row('Subject',subject,'chosen') + note(text) + tiles(['Close','Reply','Delete']));
  const reply = (to, file, subject = 'RE: your email') => panel('Send mail',row('To',to) + row('Subject',subject) + row('File',file,file==='None attached'?'warn':'good') + tiles(['Close','Clear','Send']));
  const mission = (who, price, title) => panel('Mission',row('Employer',who) + row('Payment',price+' credits') + heading(title) + tiles(['Close','Reply','Abandon']));
  const machine = copying => panel('Uplink Test Machine · File server',row('Filename','Size') + row(copying?'Downloading…':'Uplink test data', '6 GigaQuads',copying?'copying':'good') + row('Random file','3 GigaQuads') + row('Sample program','2 GigaQuads') + row('Free space','9 GigaQuads'));
  function memory(state) {
    const slots = [];
    if (state !== 'empty') slots.push(['000-001','Password_Breaker 1.0']);
    if (state === 'empty') slots.push(['000-013','Free']);
    if (state === 'copy') slots.push(['002-013','Free']);
    if (state === 'file' || state === 'full') slots.push(['002-007','Uplink test data']);
    if (state === 'file') slots.push(['008-013','Free']);
    if (state === 'full') slots.push(['008-010','Revelation 1.0'],['011-013','Revelation_Tracker 1.0']);
    slots.push(['014','File_Copier 1.0'],['015','File_Deleter 1.0'],['016','Free'],['017-020','Tutorial 1.0'],['021-023',state==='full'?'Revelation 3.0':'Free']);
    return panel('Memory Banks · 24 Gq',slots.map(([key,label])=>row(key,label,label==='Free'?'slot':label==='Uplink test data'?'data':'program')).join(''));
  }
  function result(reason, balance, awards, score) {
    return panel('Uplink · Agent WideTest',note(reason) + row('Balance', balance+' credits') + row('Special Awards', `${awards} / 12`) + row('Final Score',score,'chosen'));
  }
  const chip = `<svg class="board" viewBox="0 0 340 164" aria-hidden="true" fill="#6777cc" stroke="#9eb2ff" stroke-width="1.5">
    <path d="M4 20h332v124H4z" fill="#060b20"/><path d="M18 82H322M170 18v128M16 40H324M16 124H324" fill="none"/>
    ${[32,184].map(x=>`<g transform="translate(${x} 8)"><rect width="124" height="148" fill="#354398"/><path d="M62 15v118M10 73h104"/>
      ${[0,1,2,3].map(i=>`<rect x="${15+(i%2)*54}" y="${36+Math.floor(i/2)*45}" width="40" height="32" stroke-width="3"/>`).join('')}
      ${[0,1,2,3].map(i=>`<path d="M${25+22*i} 7v19h8V7z M${25+22*i} 121v19h8v-19z"/>`).join('')}</g>`).join('')}
    </svg>`;
  const crash = 'An outbreak of the Revelation virus forced Uplink Corporation to cease operations';
  const price = 'Two years of software development - stolen';
  const route = 'Gateway → Public Access Server → InterNIC → Uplink International Bank → Internal Services System';
  const screens = {
    route: () => map('route',route) + `<div class="route-key" aria-hidden="true">${route}</div>` + tiles(['Save','Load','Cancel','Connect']),
    hub: () => headingBar('24 March 2010','Gateway') + pair(panel('Gateway',row('128.185.0.4','Uplink Test Machine') + row('128.185.0.8','Uplink Internal Services System') + row('787.15.241.230','Uplink International Bank') + row('458.615.48.651','InterNIC') + row('234.773.0.666','Uplink Public Access Server')), '<div class="mini-map">'+map('route',ui.map)+tiles(['Disconnect'])+'</div>'),
    memory: () => memory('empty'),
    arc: () => news('25 March','Unusual hiring practices noticed by analysts','Andromeda Research Corporation, otherwise known as ARC, have been extremely busy lately. […]'),
    obituary: () => headingBar('12 April 2010','Uplink') + news('9 April','Top agent working for ARC found dead','Agent Moondawgy has been found dead in his house after an apparent suicide. […]'),
    ranking: () => ranking(false),
    'april-rank': () => ranking(true),
    finance: () => finance(3000),
    balance: () => finance(2700),
    trinity: () => pair(panel('Exchange gateway',row('Gateway ALPHA','3 750c') + row('The OMEGA Parallel Supercomputer','88 750c') + row('The TRINITY-1686a gateway','113 750c','chosen') + tiles(['Upgrade','Close'])), panel('TRINITY-1686a',chip + row('Max CPUs','8') + row('Max Memory','128 Gq'))),
    list: () => bbs(false),
    grades: () => status('Registered'),
    daily: () => panel('News Server · 24 March',row('Network Associates',"No data is secure - GigaQuads stolen in 'impossible' hack",'chosen') + row('Digi Inc',price) + row('Bridge Developments',price) + note('Network Associates discovered this morning that a massive quantity of computer data had been stolen from one of their Central Mainframes. […]')),
    menu: () => panel('Uplink · Internal Services Main Menu',list(['News Server','Mission list','Software upgrades','Hardware upgrades','Gateway upgrades','Rankings','Help','Admin'])),
    order: () => pair(panel('Uplink',heading('Software upgrades')+list(['Password_Breaker','File_Copier','File_Deleter'])),inbox('24 March','internal@Uplink.net','Mission NOT completed',"You don't appear to have attached the file.")),
    access: () => panel('Uplink Test Machine',heading('Connection terminated by remote host') + tiles(['OK'])),
    target: () => pair(machine(true),memory('copy')),
    file: () => pair(machine(false),memory('file')),
    filled: () => pair(machine(false),reply('internal@Uplink.net','Uplink test data','Mission completed')),
    bbs: () => pair(bbs(true),status('Beginner')),
    visit: () => panel('Failed to establish connection',heading('External connections not permitted')+note('The computer you tried to access will not accept external connections.')+tiles(['OK'])),
    offer: () => inbox('17 April · 00:00','internal@ARC.net',"An offer you can't refuse",'Agent WideTest, We couldn\'t help but notice that you have recently been poking around in some of our computer systems, […]'),
    ctrl2: () => inbox('13 April · 19:00','Agent Moondawgy','Warning about ARC','[Autosend - 7 day delay expired]<br>[Sent to ALL-AGENTS] […]'),
    counter: () => inbox('18 April · 08:28','internal@Arunmor.net','Counter offer from a friend','[…] Secondly, let us warn you that you are making a big mistake. […]'),
    sendfile: () => pair(panel('File',list(['Revelation','Uplink test data','Password_Breaker','Tutorial','File_Deleter','File_Copier'])),reply('internal@Arunmor.net','None attached')),
    submitted: () => reply('internal@Arunmor.net','Revelation'),
    answerfaith: () => inbox('18 April · 08:54','internal@Arunmor.net','Your recent submission','[…] We have already deposited the full reward into your account. […]'),
    chapter4: () => inbox('18 April · 13:54','internal@ARC.net','Warning','[…] This makes you our new enemy. […]'),
    orders: () => panel('Arunmor · 19 May',row('Tracer','10 000 credits')+row('TakeMeToYourLeader','30 000 credits')+row('ARCInfiltration','30 000 credits')),
    alert: () => mission('Arunmor','50 000','Prevent the outbreak of Revelation'),
    redmap: () => map('crisis',ui.outbreak) + tiles(['Save','Load','Cancel','Connect']),
    aftermath: () => `<div class="shutdown">There appears to be a serious problem<br>with our Core network service providers.<br><br>This may be the result of a virus.<br><br>We will try to restore ser<span>0 101101 010 101<br>0010 1010 001 100</span></div>`,
    reobit: () => result(crash,'25 900',1,'48 600'),
    a4: () => inbox('27 May · 12:58','internal@Arunmor.net','Arunmor has been busted',"[…] We've just been informed that Federal Agents have broken into ARCs headquarters and have arrested the staff and seized the equipment there. […]"),
    a3: () => inbox('27 May · 12:58','internal@Arunmor.net','Revelation has been destroyed',"[…] you have stopped Revelation in its tracks, you've also wiped out any trace of the virus on the Internet. […]"),
    gta: () => mission('ARC','50 000','Release the Revelation Virus into the wild'),
    memory24: () => memory('full'),
    timeoutobit: () => result('For working for Andromeda Research Corporation during the Revelation crisis','35 900',2,'79 200'),
    victoryobit: () => result(crash,'85 900',3,'151 200'),
  };
  const help = document.querySelector('#gallery-help');
  if (help) help.textContent = ui.help;
  for (const figure of document.querySelectorAll('figure')) {
    const original = figure.querySelector('a[href$=".png"]');
    if (!original) continue;
    const key = original.getAttribute('href').split('/').pop().slice(0,-4);
    if (!Object.hasOwn(screens, key)) continue;
    const screen = document.createElement('div');
    screen.className = 'game-screen';
    screen.setAttribute('role','group');
    screen.setAttribute('aria-label',original.querySelector('img').alt);
    screen.innerHTML = `<div lang="en">${screens[key]()}</div>`;
    const tools = document.createElement('div');
    tools.className = 'screen-tools';
    tools.innerHTML = `<span>${ui.diagram}</span><button type="button">${ui.show}</button><a>${ui.open}</a>`;
    tools.querySelector('a').href = original.href;
    const toggle = tools.querySelector('button');
    toggle.addEventListener('click', () => {
      original.hidden = !original.hidden;
      screen.hidden = !original.hidden;
      tools.firstChild.textContent = original.hidden ? ui.diagram : ui.screenshot;
      toggle.textContent = original.hidden ? ui.show : ui.back;
      if (tools.getBoundingClientRect().top < 70) tools.scrollIntoView({block:'start'});
    });
    original.before(tools,screen);
    original.hidden = true;
  }
})();
