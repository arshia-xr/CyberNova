from flask import Flask, render_template_string
app = Flask(__name__)

LESSONS = [
("🛡️","FOUNDATIONS","Cybersecurity 101","Learn confidentiality, integrity, availability, risk, updates and backups."),
("🔐","PRIVACY","Passwords & authentication","Explore unique passwords, multi-factor authentication and safer sign-in habits."),
("🎣","AWARENESS","Spot the phish","Learn to check senders, recognize urgency and verify unexpected requests."),
("🧩","SECURE CODING","Safer software basics","Discover input validation, dependency maintenance and secret handling."),
("🧯","RESPONSE","When something goes wrong","Learn documentation, responsible reporting and recovery basics."),
("🕵️","DIGITAL TRUST","Digital evidence","Understand accurate notes, preservation and respect for privacy.")
]
QUIZ = [
{"q":"What does C mean in the CIA security triad?","o":["Control","Confidentiality","Connection"],"a":"Confidentiality","why":"Confidentiality means information is accessible only to authorized people."},
{"q":"An unexpected message asks you to sign in urgently. What is safer?","o":["Open its link","Forward it to everyone","Verify through a trusted channel"],"a":"Verify through a trusted channel","why":"Independent verification helps avoid deceptive messages."},
{"q":"Which password habit is safer?","o":["Reuse one password","Use unique passwords","Share passwords"],"a":"Use unique passwords","why":"Unique passwords reduce the impact if one account is compromised."}
]
HTML = r"""
<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>CyberNova | Learn Cybersecurity</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono&family=Space+Grotesk:wght@400;500;600;700&display=swap');
:root{--bg:#080d18;--line:#1d3047;--text:#e8f0fb;--muted:#91a4bd;--cyan:#58e6d0}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:radial-gradient(ellipse at 75% -10%,#18304b,transparent 38%),var(--bg);color:var(--text);font-family:'Space Grotesk',sans-serif}
.wrap{width:min(1100px,calc(100% - 36px));margin:auto}nav{height:74px;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid #ffffff18}
.logo{font-weight:700;font-size:20px}.logo span{color:var(--cyan)}.logo small{display:block;color:var(--muted);font:10px 'DM Mono';letter-spacing:2px}.links{display:flex;gap:24px;color:var(--muted);font-size:13px}.pill{font:11px 'DM Mono';color:var(--cyan);border:1px solid #58e6d044;padding:8px 12px;border-radius:30px}
.hero{padding:75px 0 60px;display:grid;grid-template-columns:1.2fr .8fr;gap:40px;align-items:center}.eyebrow,.tag{font:11px 'DM Mono';letter-spacing:2px;color:var(--cyan)}
h1{font-size:clamp(42px,6vw,70px);line-height:1.03;letter-spacing:-3px;margin:16px 0}.gradient{background:linear-gradient(90deg,var(--cyan),#91aaff,#bd91ff);background-clip:text;color:transparent}
.lead{color:var(--muted);line-height:1.8;max-width:600px}.btn{display:inline-block;background:var(--cyan);color:#06121a;padding:13px 18px;border:0;border-radius:8px;font-weight:700;font-size:13px;margin:18px 8px 0 0;text-decoration:none;cursor:pointer}.secondary{background:#ffffff08;color:var(--text);border:1px solid var(--line)}
.terminal{background:#08111f;border:1px solid #29425b;border-radius:14px;padding:22px;box-shadow:0 20px 70px #0008}.dots{color:#ff7185;letter-spacing:5px;border-bottom:1px solid var(--line);padding-bottom:14px}.term{font:12px/2 'DM Mono';color:#a5b7ca}.term b{color:var(--cyan)}.ok{color:#75e6a8}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:0 0 65px}.stat,.card{border:1px solid var(--line);border-radius:12px;background:#ffffff05;padding:18px}.stat strong{display:block;color:var(--cyan);font-size:23px}.stat span{color:var(--muted);font:10px 'DM Mono'}
section{padding:20px 0 65px}.heading{display:flex;justify-content:space-between;align-items:end;margin-bottom:24px}.heading h2{font-size:30px;margin:8px 0}.heading p{color:var(--muted);font-size:13px;max-width:350px;line-height:1.6}.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:15px}.card{background:linear-gradient(145deg,#121f32,#0c1422);transition:.2s}.card:hover{transform:translateY(-4px);border-color:#58e6d077}.emoji{font-size:26px}.tag{font-size:10px;margin-top:15px}.card h3{margin:8px 0}.card p{color:var(--muted);font-size:12px;line-height:1.7}
.quizbox{border:1px solid #2b4058;border-radius:15px;background:linear-gradient(120deg,#111e31,#0c1422);padding:28px;display:grid;grid-template-columns:.8fr 1.2fr;gap:30px}.quizbox h2{font-size:28px}.question{font-weight:600;margin:12px 0}.option{display:block;width:100%;text-align:left;background:#ffffff08;border:1px solid var(--line);color:var(--text);padding:12px;margin:8px 0;border-radius:8px;cursor:pointer}.option:hover{border-color:var(--cyan)}.feedback{color:var(--cyan);font-size:12px;line-height:1.7;min-height:35px}.note{border-left:2px solid var(--cyan);padding:12px;color:var(--muted);font-size:12px;background:#58e6d008}
footer{border-top:1px solid var(--line);padding:24px 0;color:var(--muted);font:10px 'DM Mono';display:flex;justify-content:space-between}
@media(max-width:720px){.hero,.quizbox{grid-template-columns:1fr}.grid{grid-template-columns:1fr 1fr}.links{display:none}}@media(max-width:470px){.grid{grid-template-columns:1fr}.heading{display:block}}
</style></head><body><div class="wrap">
<nav><a class="logo">CYBER<span>NOVA</span><small>LEARN • THINK • PROTECT</small></a><div class="links"><a href="#learn">Learning paths</a><a href="#quiz">Quick quiz</a><a href="#about">About</a></div><span class="pill">● LEARNING MODE</span></nav>
<header class="hero"><div><div class="eyebrow">/// YOUR GATEWAY TO DIGITAL SAFETY</div><h1>Think smarter.<br><span class="gradient">Stay safer online.</span></h1><p class="lead">Explore cybersecurity through clear lessons, practical awareness tips, and bite-sized challenges. Built for curious minds — from beginner to future security pro.</p><a class="btn" href="#learn">Explore learning paths ↗</a><a class="btn secondary" href="#quiz">Take the mini quiz</a></div>
<div class="terminal"><div class="dots">● ● ●</div><p class="term"><b>visitor@cybernova</b>:~$ open learning_hub<br>Initializing knowledge modules...<br><span class="ok">[OK]</span> Privacy basics loaded<br><span class="ok">[OK]</span> Threat awareness loaded<br><span class="ok">[OK]</span> Secure coding loaded<br>Ready to learn ▌</p></div></header>
<div class="stats"><div class="stat"><strong>06</strong><span>LEARNING MODULES</span></div><div class="stat"><strong>03</strong><span>QUICK QUESTIONS</span></div><div class="stat"><strong>∞</strong><span>CURIOSITY LEVEL</span></div></div>
<section id="learn"><div class="heading"><div><div class="eyebrow">01 / EXPLORE</div><h2>Choose your learning path</h2></div><p>Build a strong foundation with approachable topics for everyday digital life.</p></div><div class="grid">
{% for icon,tag,title,desc in lessons %}<article class="card"><div class="emoji">{{icon}}</div><div class="tag">{{tag}}</div><h3>{{title}}</h3><p>{{desc}}</p></article>{% endfor %}
</div></section>
<section id="quiz"><div class="quizbox"><div><div class="eyebrow">02 / TEST YOUR KNOWLEDGE</div><h2>Quick cyber check.</h2><p class="lead">Three short questions. Learn from the explanations and build better digital habits.</p><div class="note">Educational quiz only. It does not test devices, accounts, or networks.</div></div><div><div class="eyebrow" id="progress">QUESTION 01 / 03</div><div class="question" id="question"></div><div id="options"></div><div class="feedback" id="feedback" aria-live="polite"></div><button class="btn" id="next" hidden>Next question →</button></div></div></section>
<section id="about"><div class="eyebrow">03 / ABOUT THIS PROJECT</div><h2>Knowledge is your first layer of defense.</h2><p class="lead">CyberNova is an educational project made with Python and Flask. It focuses on awareness and responsible learning — no scanning, exploitation, or interaction with other people's systems.</p></section>
<footer><span>© 2026 CYBERNOVA — EDUCATION FIRST</span><span>MADE WITH PYTHON + FLASK</span></footer></div>
<script>
const quiz={{quiz|tojson}};let i=0,score=0,answered=false;const q=document.getElementById('question'),opts=document.getElementById('options'),fb=document.getElementById('feedback'),next=document.getElementById('next');
function render(){answered=false;let x=quiz[i];document.getElementById('progress').textContent=`QUESTION 0${i+1} / 03`;q.textContent=x.q;opts.innerHTML='';fb.textContent='';next.hidden=true;x.o.forEach(v=>{let b=document.createElement('button');b.className='option';b.textContent=v;b.onclick=()=>choose(v);opts.appendChild(b)})}
function choose(v){if(answered)return;answered=true;let x=quiz[i],ok=v===x.a;if(ok)score++;[...opts.children].forEach(b=>{b.disabled=true;if(b.textContent===x.a)b.style.borderColor='#58e6d0'});fb.textContent=(ok?'✓ Correct. ':'Not quite. ')+x.why;next.textContent=i===2?'See your result →':'Next question →';next.hidden=false}
next.onclick=()=>{if(i<2){i++;render()}else{q.textContent=`You scored ${score} out of 3.`;opts.innerHTML='';fb.textContent='Keep exploring the learning paths and try again later.';next.hidden=true;document.getElementById('progress').textContent='QUIZ COMPLETE'}};render();
</script></body></html>
"""
@app.get("/")
def home():
    return render_template_string(HTML, lessons=LESSONS, quiz=QUIZ)

if __name__ == "__main__":
    app.run(debug=True)
