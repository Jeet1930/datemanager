<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>Online Date — Invitation</title>
  <style>
    :root{
      --bg1:#fff7fb; --bg2:#fffaf0; --card:#ffffff; --accent:#ff6b91; --accent-2:#ffb86b; --muted:#7b7b7b; --glass: rgba(255,255,255,0.7);
      --success: #10b981; --danger:#ef4444; --shadow: 0 10px 30px rgba(15,15,15,0.08);
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial;
    }
    *{box-sizing:border-box}
    html,body{height:100%}
    body{
      margin:0;
      background:linear-gradient(135deg,var(--bg1),var(--bg2));
      display:flex;align-items:center;justify-content:center;padding:24px;
      -webkit-font-smoothing:antialiased;
    }
    .wrap{width:100%;max-width:1100px}
    .card{background:var(--card);border-radius:18px;padding:20px;box-shadow:var(--shadow);backdrop-filter: blur(6px);}
    header{display:flex;align-items:flex-start;justify-content:space-between;gap:12px}
    h1{margin:0;font-size:26px;letter-spacing:-0.02em}
    .sub{color:var(--muted);font-size:13px}
    .grid{display:grid;grid-template-columns:1fr;gap:18px;margin-top:18px}
    @media(min-width:900px){.grid{grid-template-columns:320px 1fr 320px}}

    /* RSVP column */
    .panel{padding:14px;border-radius:12px;background:linear-gradient(180deg,#fff,#fffaf7)}
    label{font-size:13px;color:#444;display:block;margin-bottom:6px}
    input[type=text],select,textarea{width:100%;padding:10px;border-radius:8px;border:1px solid #eee;font-size:14px}
    .btn{display:inline-flex;align-items:center;gap:8px;padding:10px 14px;border-radius:10px;border:0;cursor:pointer}
    .btn-primary{background:linear-gradient(90deg,var(--accent),var(--accent-2));color:white;box-shadow:0 6px 18px rgba(255,107,145,0.18)}
    .btn-ghost{background:transparent;border:1px solid #eee}
    .small{font-size:13px}
    .coffee-preview{display:flex;align-items:center;gap:10px;margin-top:12px}

    /* middle */
    .card-mid{padding:14px;border-radius:12px}
    .poll-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:10px;margin-top:8px}
    .poll-btn{padding:10px;border-radius:10px;border:1px dashed #eee;text-align:left;cursor:pointer}
    .poll-btn.voted{opacity:0.6}
    .wheel{display:flex;gap:8px;align-items:center;margin-top:12px}
    .wheel-display{flex:1;padding:12px;border-radius:10px;border:1px solid #eee;text-align:center;font-weight:600}

    /* right */
    .card-right{padding:14px;border-radius:12px;background:linear-gradient(180deg,#f8fff8,#ffffff)}
    .timer{font-family: 'Courier New',monospace;font-size:34px;text-align:center}
    .controls{display:flex;gap:8px;margin-top:10px}

    /* progress */
    .progress-wrap{margin-top:14px}
    .progress{height:10px;background:#f1f1f1;border-radius:999px;overflow:hidden}
    .progress > i{display:block;height:100%;background:linear-gradient(90deg,var(--accent),var(--accent-2));width:0%}

    /* footer */
    footer{margin-top:18px;display:flex;justify-content:space-between;align-items:center;gap:10px}
    .ghost{background:transparent;border:1px solid #eee;padding:10px;border-radius:10px}

    /* confetti */
    .confetti{position:fixed;pointer-events:none;left:0;top:0;width:100%;height:100%;overflow:hidden}
    .piece{position:absolute;font-size:18px;will-change:transform,opacity}

    /* small helpers */
    .muted{color:var(--muted);font-size:13px}
    .between{display:flex;align-items:center;justify-content:space-between}
    .copy-msg{width:100%;padding:10px;border-radius:8px;border:1px dashed #eee;margin-top:8px;font-size:13px}
  </style>
</head>
<body>
  <div class="wrap">
    <div class="card">
      <header>
        <div>
          <h1>Online Date — You're invited ✨</h1>
          <div class="sub">Sunday — <strong>Nov 9, 2025</strong> • 3:00 PM — 6:00 PM (IST)</div>
        </div>
        <div style="text-align:right">
          <div class="sub">Countdown</div>
          <div id="countdown" style="font-family:monospace;font-weight:700">--:--:--</div>
        </div>
      </header>

      <div class="grid">
        <!-- left: RSVP + Coffee -->
        <section class="panel">
          <h3 style="margin:0 0 8px 0">RSVP & Coffee</h3>
          <p class="muted small">Say your name, RSVP and pick a drink (I’ll put together a playlist for your choice).</p>

          <label for="name">Your name</label>
          <input id="name" type="text" placeholder="Type your name...">

          <div style="margin-top:10px;display:flex;gap:8px">
            <button id="yesBtn" class="btn btn-primary small" title="I'll be there">Yes, I'll be there</button>
            <button id="noBtn" class="btn btn-ghost small">Can't make it</button>
          </div>

          <div id="rsvpMsg" class="muted" style="margin-top:10px"></div>

          <label style="margin-top:12px">Choose your coffee</label>
          <select id="coffee">
            <option>Cappuccino</option>
            <option>Latte</option>
            <option>Flat White</option>
            <option>Espresso</option>
            <option>Matcha Latte</option>
            <option>Iced Coffee</option>
          </select>

          <div class="coffee-preview">
            <div style="width:56px;height:56px;border-radius:12px;background:linear-gradient(180deg,#fff4f8,#fff);display:flex;align-items:center;justify-content:center;font-size:26px">☕</div>
            <div>
              <div class="small">Selected</div>
              <div id="coffeeLabel" style="font-weight:700">Cappuccino</div>
            </div>
          </div>

        </section>

        <!-- middle: trends poll + wheel -->
        <section class="card-mid" style="background:linear-gradient(180deg,#fff,#f9faff)">
          <h3 style="margin:0 0 6px 0">Instagram Trends — Vote & Play</h3>
          <p class="muted small">Pick one trend we'll try during our recreation time.</p>

          <div class="poll-grid" id="pollArea">
            <!-- poll buttons injected -->
          </div>

          <div style="margin-top:12px">
            <h4 style="margin:0 0 6px 0">Spin the Wheel (recreation picker)</h4>
            <div class="wheel">
              <div class="wheel-display" id="wheelDisplay">Press spin to pick</div>
              <button id="spinBtn" class="btn btn-primary small">Spin</button>
            </div>
          </div>

          <div style="margin-top:12px">
            <h4 style="margin:0 0 6px 0">Share message</h4>
            <textarea id="shareText" class="copy-msg" rows="2">Join me Nov 9, 2025 3PM IST — we'll do coffee, try an Insta trend, then study together! RSVP: (your name)</textarea>
            <div style="display:flex;gap:8px;margin-top:8px">
              <button id="copyShare" class="btn btn-primary small">Copy message</button>
              <button id="copyLink" class="btn btn-ghost small">Copy meeting placeholder</button>
            </div>
          </div>
        </section>

        <!-- right: study timer + progress -->
        <section class="card-right">
          <h3 style="margin:0 0 6px 0">Study Session</h3>
          <p class="muted small">Pomodoro-style study timer — 25 min focus / 5 min break.</p>

          <div style="margin-top:8px;text-align:center">
            <div class="timer" id="studyTimer">25:00</div>
            <div class="controls">
              <button id="startStudy" class="btn btn-primary small">Start</button>
              <button id="pauseStudy" class="btn btn-ghost small">Pause</button>
              <button id="resetStudy" class="btn btn-ghost small">Reset</button>
            </div>
            <div class="muted small" style="margin-top:6px" id="studyState">Focus time</div>
          </div>

          <div class="progress-wrap">
            <h4 style="margin:8px 0 6px 0">Event progress</h4>
            <div class="progress"><i id="progBar"></i></div>
            <div class="muted small" style="margin-top:6px" id="progText">0% through the scheduled time</div>
          </div>
        </section>
      </div>

      <footer>
        <div style="display:flex;gap:8px;align-items:center">
          <button id="copyEvent" class="btn btn-primary small">Copy Event Message</button>
          <button id="hostTips" class="ghost">Quick Host Tips</button>
        </div>
        <div class="muted small">Made with ♥ — edit the file to customize text & links</div>
      </footer>
    </div>
  </div>

  <div class="confetti" id="confetti"></div>

  <script>
    // ---------- Configuration & times ----------
    // Using IST (Asia/Kolkata). Event: Nov 9, 2025 15:00 to 18:00 IST
    const eventStart = new Date('2025-11-09T09:30:00Z'); // 15:00 IST
    const eventEnd = new Date('2025-11-09T12:30:00Z');   // 18:00 IST

    // ---------- Countdown ----------
    const cdEl = document.getElementById('countdown');
    function updateCountdown(){
      const now = new Date();
      let diff = Math.max(0, eventStart - now);
      const d = Math.floor(diff / (1000*60*60*24));
      diff -= d * (1000*60*60*24);
      const h = Math.floor(diff / (1000*60*60));
      diff -= h * (1000*60*60);
      const m = Math.floor(diff / (1000*60));
      const s = Math.floor((diff / 1000) % 60);
      cdEl.textContent = `${d}d ${String(h).padStart(2,'0')}h ${String(m).padStart(2,'0')}m ${String(s).padStart(2,'0')}s`;
    }
    updateCountdown(); setInterval(updateCountdown,1000);

    // ---------- RSVP ----------
    const yesBtn = document.getElementById('yesBtn');
    const noBtn = document.getElementById('noBtn');
    const nameInput = document.getElementById('name');
    const rsvpMsg = document.getElementById('rsvpMsg');
    const coffeeSelect = document.getElementById('coffee');
    const coffeeLabel = document.getElementById('coffeeLabel');

    yesBtn.addEventListener('click', ()=>{
      const who = nameInput.value.trim() || 'Love';
      rsvpMsg.textContent = `Amazing, ${who}! I’ll have a ${coffeeSelect.value} ready — see you at 3 PM.`;
      rsvpMsg.style.color = getComputedStyle(document.documentElement).getPropertyValue('--accent') || '';
      burstConfetti();
    });
    noBtn.addEventListener('click', ()=>{
      rsvpMsg.textContent = `Oh no — I’ll miss you. We can reschedule 💛`;
      rsvpMsg.style.color = '#666';
    });
    coffeeSelect.addEventListener('change', ()=>{
      coffeeLabel.textContent = coffeeSelect.value;
      // small playful audio hook: we could play a small tone (omitted to avoid autoplay issues)
    });

    // ---------- Poll ----------
    const pollArea = document.getElementById('pollArea');
    const trends = [
      {id:1,title:'Aesthetic Room Tour',votes:0},
      {id:2,title:'Mini Dance Trend',votes:0},
      {id:3,title:'3-Style Outfit Switch',votes:0},
      {id:4,title:'Quick Meme Recreate',votes:0},
    ];
    let hasVoted = false;
    function renderPoll(){
      pollArea.innerHTML='';
      trends.forEach(t=>{
        const b = document.createElement('button');
        b.className='poll-btn';
        if(hasVoted) b.classList.add('voted');
        b.innerHTML = `<div style="font-weight:700">${t.title}</div><div class="muted small">Votes: <span data-id="${t.id}">${t.votes}</span></div>`;
        b.addEventListener('click', ()=>{
          if(hasVoted) return; t.votes++; hasVoted=true; renderPoll();
        });
        pollArea.appendChild(b);
      });
    }
    renderPoll();

    // ---------- Wheel (text-based spin) ----------
    const wheelOptions = ['Sing 10s','Do the trending move','Share a childhood photo','Do a funny voice-over','Compliment challenge'];
    const wheelDisplay = document.getElementById('wheelDisplay');
    const spinBtn = document.getElementById('spinBtn');
    let spinning = false;
    spinBtn.addEventListener('click', ()=>{
      if(spinning) return; spinning = true; wheelDisplay.textContent='Spinning...';
      let rounds = 20 + Math.floor(Math.random()*30);
      let i=0;
      const iv = setInterval(()=>{
        wheelDisplay.textContent = wheelOptions[i % wheelOptions.length];
        i++;
        if(i>rounds){ clearInterval(iv); spinning=false; burstConfetti(20); }
      },80);
    });

    // ---------- Share / copy ----------
    const copyShare = document.getElementById('copyShare');
    const copyLink = document.getElementById('copyLink');
    const shareText = document.getElementById('shareText');
    const copyEvent = document.getElementById('copyEvent');

    copyShare.addEventListener('click', ()=>{
      navigator.clipboard?.writeText(shareText.value).then(()=>{ flashMsg('Copied message to clipboard!') });
    });
    copyLink.addEventListener('click', ()=>{
      navigator.clipboard?.writeText('Video room link: (paste your link here)').then(()=>{ flashMsg('Copied placeholder meeting link!') });
    });
    copyEvent.addEventListener('click', ()=>{
      const who = nameInput.value.trim() || '(your name)';
      const msg = `Nov 9, 2025 15:00 IST — Online Date (3-6pm). Join via: (paste your link) — RSVP: ${who}`;
      navigator.clipboard?.writeText(msg).then(()=>{ burstConfetti(); flashMsg('Event message copied!') });
    });

    function flashMsg(text){
      const el = document.createElement('div');
      el.textContent = text; el.style.position='fixed'; el.style.right='20px'; el.style.bottom='20px'; el.style.padding='10px 14px'; el.style.background='rgba(0,0,0,0.8)'; el.style.color='white'; el.style.borderRadius='8px'; el.style.zIndex=9999;
      document.body.appendChild(el);
      setTimeout(()=>el.style.opacity='0',1800); setTimeout(()=>el.remove(),2400);
    }

    // ---------- Study timer (pomodoro) ----------
    const studyTimer = document.getElementById('studyTimer');
    const startStudy = document.getElementById('startStudy');
    const pauseStudy = document.getElementById('pauseStudy');
    const resetStudy = document.getElementById('resetStudy');
    const studyState = document.getElementById('studyState');

    let studySeconds = 25*60; // default
    let studyRunning = false;
    let isBreak = false;
    let studyIv = null;

    function formatMMSS(sec){ const m=Math.floor(sec/60); const s=sec%60; return `${String(m).padStart(2,'0')}:${String(s).padStart(2,'0')}` }
    function renderStudy(){ studyTimer.textContent = formatMMSS(studySeconds); studyState.textContent = isBreak ? 'Break time' : 'Focus time'; }
    renderStudy();

    function stepStudy(){
      if(studySeconds<=0){
        // toggle
        isBreak = !isBreak; studyRunning=false; clearInterval(studyIv);
        studySeconds = isBreak ? 5*60 : 25*60; renderStudy(); flashMsg(isBreak? 'Break started!' : 'Focus session started!');
        return;
      }
      studySeconds--; renderStudy();
    }

    startStudy.addEventListener('click', ()=>{
      if(studyRunning) return; studyRunning=true; studyIv = setInterval(stepStudy,1000);
    });
    pauseStudy.addEventListener('click', ()=>{ studyRunning=false; clearInterval(studyIv); });
    resetStudy.addEventListener('click', ()=>{ studyRunning=false; clearInterval(studyIv); isBreak=false; studySeconds=25*60; renderStudy(); });

    // ---------- Event progress bar ----------
    const progBar = document.getElementById('progBar');
    const progText = document.getElementById('progText');
    function updateProg(){ const now = new Date(); const total = eventEnd - eventStart; const passed = now - eventStart; let p = Math.round(Math.max(0,Math.min(1,passed/total))*100); progBar.style.width = p + '%'; progText.textContent = p + '% through the scheduled time'; }
    updateProg(); setInterval(updateProg,15000);

    // ---------- Confetti (emoji) ----------
    const confettiRoot = document.getElementById('confetti');
    const emojis = ['🎉','✨','💖','🥳','🌸','☕','💫'];
    function burstConfetti(count=30){ for(let i=0;i<count;i++){ spawnPiece(); } }
    function spawnPiece(){
      const el = document.createElement('div'); el.className='piece'; el.textContent = emojis[Math.floor(Math.random()*emojis.length)];
      const x = Math.random()*100; const y = -10 - Math.random()*10; el.style.left = x + '%'; el.style.top = y + '%'; el.style.opacity = '1'; el.style.transform = `translateY(0) rotate(0deg)`;
      confettiRoot.appendChild(el);
      const dx = (Math.random()-0.5)*200; const dy = 200 + Math.random()*300; const rot = (Math.random()-0.5)*720;
      requestAnimationFrame(()=>{
        el.style.transition = 'transform 1.8s cubic-bezier(.2,.9,.2,1),opacity 1.8s';
        el.style.transform = `translate(${dx}px,${dy}px) rotate(${rot}deg)`;
        el.style.opacity = '0';
      });
      setTimeout(()=>el.remove(),2000);
    }

    // ---------- Host tips ----------
    document.getElementById('hostTips').addEventListener('click', ()=>{
      const tips = [
        'Quick host tips:\n• Test your mic & camera 5 min before.\n• Have a cozy background or blurred.\n• Keep a playlist ready (I linked coffee to playlist).',
        'Fun idea: send a little PDF menu beforehand (desserts, drinks) and ask them to pick.'
      ];
      alert(tips.join('\n\n'));
    });

    // ---------- small autosave to localStorage for name + coffee + poll ----------
    function loadState(){ try{
      const s=JSON.parse(localStorage.getItem('invite-state')||'{}'); if(s.name) nameInput.value=s.name; if(s.coffee) coffeeSelect.value=s.coffee; if(s.voted) hasVoted=true; if(s.trends) { JSON.parse(s.trends).forEach((v,i)=>trends[i].votes=v); }
    }catch(e){}
    }
    function saveState(){ try{ localStorage.setItem('invite-state', JSON.stringify({name:nameInput.value,coffee:coffeeSelect.value,voted:hasVoted,trends: JSON.stringify(trends.map(t=>t.votes)) })) }catch(e){}
    }
    nameInput.addEventListener('input', saveState); coffeeSelect.addEventListener('change', ()=>{ saveState(); });
    setInterval(saveState,3000);
    loadState(); renderPoll();

    // ---------- accessibility: keyboard shortcuts ----------
    window.addEventListener('keydown',(e)=>{
      if(e.key==='c' && (e.ctrlKey||e.metaKey)){ e.preventDefault(); burstConfetti(); flashMsg('Confetti!'); }
    });

    // finished
  </script>
</body>
</html>
