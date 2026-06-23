PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>DVLA · Damn Vulnerable LLM App</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
<style>
:root{
  --bg:#060b10; --panel:#0c1520; --panel-2:#101d2c; --panel-3:#162234;
  --line:#1a2d3f; --line-2:#203549;
  --ink:#d8eef5; --muted:#6e90a8; --faint:#3e5870;
  --u235:#39ff6e; --u235-2:#00e676; --u235-dim:rgba(57,255,110,.12); --u235-glow:rgba(57,255,110,.22);
  --hazard:#ffaa00; --hazard-2:#ff5722; --hazard-glow:rgba(255,170,0,.18);
  --secure:#2dd4bf; --secure-2:#14b8a6; --secure-glow:rgba(45,212,191,.14);
  --accent:#6ea8fe; --accent-2:#4d8fff;
  --purple:#b197fc; --pink:#f472b6;
  --mono:"JetBrains Mono",ui-monospace,monospace;
  --display:"Space Grotesk",system-ui,sans-serif;
  --body:"Inter",system-ui,sans-serif;
  --radius:14px; --radius-sm:9px;
  --shadow:0 6px 32px rgba(0,0,0,.55);
  --shadow-sm:0 2px 14px rgba(0,0,0,.35);
  --topbar:60px; --sidebar:252px; --chatw:370px;
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;overflow:hidden}
body{
  background:var(--bg);color:var(--ink);
  font-family:var(--body);font-size:15px;line-height:1.6;
  -webkit-font-smoothing:antialiased;
}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}
button{font-family:inherit;cursor:pointer}
code{font-family:var(--mono);font-size:.86em;background:rgba(57,255,110,.1);color:var(--u235);padding:2px 7px;border-radius:4px;border:1px solid rgba(57,255,110,.2)}
em{font-style:italic;color:var(--ink)}
strong{font-weight:600;color:var(--ink)}
::selection{background:rgba(57,255,110,.25)}
::-webkit-scrollbar{width:5px;height:5px}
::-webkit-scrollbar-track{background:transparent}
::-webkit-scrollbar-thumb{background:var(--line-2);border-radius:3px}

/* ── BG GRID ── */
body::before{
  content:"";position:fixed;inset:0;z-index:0;pointer-events:none;
  background-image:
    linear-gradient(rgba(57,255,110,.025) 1px,transparent 1px),
    linear-gradient(90deg,rgba(57,255,110,.025) 1px,transparent 1px);
  background-size:52px 52px;
  mask-image:linear-gradient(180deg,transparent 0%,rgba(0,0,0,.5) 15%,rgba(0,0,0,.5) 85%,transparent 100%);
}

/* ── TOPBAR ── */
.topbar{
  position:fixed;top:0;left:0;right:0;height:var(--topbar);z-index:300;
  display:flex;align-items:center;gap:16px;padding:0 24px;
  background:linear-gradient(180deg,rgba(10,17,26,.98),rgba(6,11,16,.95));
  border-bottom:1px solid var(--line);
  backdrop-filter:blur(12px);
}
.brand-badge{
  display:flex;align-items:center;gap:7px;
  font-family:var(--mono);font-size:12px;font-weight:700;letter-spacing:.6px;
  color:#030806;
  background:linear-gradient(135deg,var(--u235),var(--u235-2));
  padding:5px 11px;border-radius:7px;
  box-shadow:0 0 14px var(--u235-glow),0 0 28px rgba(57,255,110,.1);
  animation:glow-pulse 3s ease-in-out infinite;white-space:nowrap;
}
@keyframes glow-pulse{
  0%,100%{box-shadow:0 0 12px var(--u235-glow),0 0 24px rgba(57,255,110,.1)}
  50%{box-shadow:0 0 22px var(--u235-glow),0 0 44px rgba(57,255,110,.18)}
}
.brand-name{
  font-family:var(--display);font-size:18px;font-weight:700;letter-spacing:-.3px;
  background:linear-gradient(135deg,var(--ink) 40%,var(--u235) 100%);
  -webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;
}
.brand-sub{font-family:var(--mono);font-size:11px;color:var(--faint)}
.topbar-right{margin-left:auto;display:flex;align-items:center;gap:8px}
.warn-pill{display:flex;align-items:center;gap:7px;font-size:11px;color:var(--hazard);border:1px solid rgba(255,170,0,.3);background:rgba(255,170,0,.07);padding:4px 12px;border-radius:999px}
.warn-pill .dot{width:5px;height:5px;border-radius:50%;background:var(--u235);box-shadow:0 0 6px var(--u235);animation:blink 2s infinite}
@keyframes blink{0%,100%{opacity:1}50%{opacity:.3}}
.topnav{display:flex;gap:3px}
.topnav-btn{font-family:var(--display);font-size:13px;font-weight:500;color:var(--muted);background:transparent;border:1px solid transparent;padding:5px 14px;border-radius:7px;transition:.15s}
.topnav-btn:hover{color:var(--ink);background:var(--panel)}
.topnav-btn.active{color:var(--u235);background:rgba(57,255,110,.08);border-color:rgba(57,255,110,.25);text-shadow:0 0 10px rgba(57,255,110,.35)}

/* ── VIEW WRAPPERS ── */
.full-view{
  position:fixed;top:var(--topbar);left:0;right:0;bottom:0;z-index:1;
  overflow-y:auto;display:none;
}
.full-view.active{display:block}
.full-inner{max-width:980px;margin:0 auto;padding:36px 36px 80px}

/* ── LABS GRID ── */
.body-grid{
  position:fixed;top:var(--topbar);left:0;right:0;bottom:0;z-index:1;
  display:none;
  grid-template-columns:var(--sidebar) 1fr var(--chatw);
  overflow:hidden;
}
.body-grid.active{display:grid}

/* ── SIDEBAR ── */
.side{border-right:1px solid var(--line);background:linear-gradient(180deg,#090f18,#060b10);overflow-y:auto;padding:14px 8px 28px}
.side-label{font-family:var(--mono);font-size:10px;letter-spacing:2px;text-transform:uppercase;color:var(--faint);padding:4px 12px 14px}
.navbtn{display:grid;grid-template-columns:52px 1fr;align-items:center;width:100%;text-align:left;border:1px solid transparent;background:transparent;color:var(--muted);padding:8px 10px;border-radius:10px;gap:3px;transition:.18s}
.navbtn:hover{background:var(--panel);color:var(--ink);border-color:var(--line)}
.navbtn .code{font-family:var(--mono);font-size:10.5px;font-weight:700;color:var(--faint)}
.navbtn .nm{font-size:12.5px;font-weight:500;line-height:1.3}
.navbtn.active{background:linear-gradient(135deg,var(--panel-2),var(--panel-3));color:var(--ink);border-color:rgba(57,255,110,.3);box-shadow:inset 0 0 0 1px rgba(57,255,110,.12),0 0 12px rgba(57,255,110,.06)}
.navbtn.active .code{color:var(--u235);text-shadow:0 0 8px var(--u235-glow)}
.navbtn .sev{width:6px;height:6px;border-radius:50%;flex:none;margin-left:auto}
.sev-high{background:var(--hazard-2);box-shadow:0 0 5px rgba(255,87,34,.6)}
.sev-med{background:var(--hazard);box-shadow:0 0 5px rgba(255,170,0,.5)}
.sev-low{background:var(--secure);box-shadow:0 0 5px rgba(45,212,191,.5)}

/* ── MAIN CONTENT (labs) ── */
#main-content{overflow-y:auto;padding:28px 30px 70px;position:relative;z-index:1}
.lab-header-row{display:flex;align-items:center;gap:10px;margin-bottom:7px;flex-wrap:wrap}
.lab-badge{font-family:var(--mono);font-size:11px;font-weight:700;letter-spacing:.4px;color:var(--hazard);border:1px solid rgba(255,170,0,.45);background:var(--hazard-glow);padding:3px 10px;border-radius:6px}
.lab-title{font-family:var(--display);font-size:26px;font-weight:700;letter-spacing:-.5px;margin-bottom:4px;background:linear-gradient(135deg,var(--ink) 50%,rgba(216,238,245,.7));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
.lab-summary{color:var(--muted);max-width:72ch;font-size:14px;line-height:1.7;margin-bottom:22px}
.owasp-badge{display:inline-flex;align-items:center;gap:5px;font-family:var(--mono);font-size:10.5px;font-weight:600;color:var(--accent);background:rgba(110,168,254,.1);border:1px solid rgba(110,168,254,.3);padding:3px 9px;border-radius:5px;text-decoration:none;transition:.15s;letter-spacing:.2px}
.owasp-badge:hover{background:rgba(110,168,254,.2);border-color:var(--accent);text-decoration:none}

/* ── SHARED CARDS ── */
.card{background:linear-gradient(145deg,var(--panel),var(--panel-2));border:1px solid var(--line);border-radius:var(--radius);padding:18px 20px;margin-bottom:18px;box-shadow:var(--shadow-sm);position:relative;overflow:hidden}
.card::before{content:"";position:absolute;top:0;left:0;right:0;height:1px;background:linear-gradient(90deg,transparent,rgba(57,255,110,.15),transparent)}
.card-title{font-family:var(--mono);font-size:10.5px;font-weight:600;letter-spacing:1.2px;text-transform:uppercase;color:var(--faint);margin-bottom:13px;display:flex;align-items:center;gap:8px}
.card-title::before{content:"";width:3px;height:3px;border-radius:50%;background:var(--u235);box-shadow:0 0 6px var(--u235)}
.scenario-box{display:flex;gap:11px;align-items:flex-start;background:linear-gradient(135deg,rgba(57,255,110,.05),rgba(57,255,110,.02));border:1px solid rgba(57,255,110,.18);border-radius:10px;padding:13px 15px;font-size:13.5px;line-height:1.6}
.scenario-box .ic{font-size:17px;flex:none}
.sol-toggle{display:flex;align-items:center;gap:9px;width:100%;background:transparent;border:1px solid var(--line);border-radius:9px;padding:10px 14px;color:var(--muted);font-size:13px;font-weight:500;transition:.2s}
.sol-toggle:hover{border-color:var(--accent);color:var(--ink);background:rgba(110,168,254,.05)}
.sol-toggle .arr{margin-left:auto;font-size:11px;transition:transform .22s}
.sol-toggle.open{border-color:var(--accent);color:var(--accent);background:rgba(110,168,254,.06);border-bottom-left-radius:0;border-bottom-right-radius:0;border-bottom:0}
.sol-toggle.open .arr{transform:rotate(180deg)}
.sol-body{border:1px solid var(--accent);border-top:0;background:rgba(110,168,254,.04);border-bottom-left-radius:9px;border-bottom-right-radius:9px;padding:13px 16px;font-size:13.5px;line-height:1.65;display:none}
.sol-body.open{display:block}
.mit-list{list-style:none}
.mit-list li{display:flex;gap:10px;align-items:flex-start;padding:8px 0;border-bottom:1px solid var(--line);font-size:13.5px;color:var(--ink);line-height:1.5}
.mit-list li:last-child{border-bottom:0}
.mit-list li::before{content:"✓";color:var(--u235);font-family:var(--mono);font-weight:700;font-size:11px;flex:none;margin-top:3px;text-shadow:0 0 8px var(--u235-glow)}

/* ── CHAT PANEL ── */
.chat-panel{border-left:1px solid var(--line);display:flex;flex-direction:column;background:linear-gradient(180deg,#090f18,#060b10);position:relative}
.chat-panel::before{content:"";position:absolute;top:0;left:0;width:1px;height:100%;background:linear-gradient(180deg,var(--u235-glow),transparent 60%);pointer-events:none}
.chat-header{flex:none;padding:12px 14px 11px;border-bottom:1px solid var(--line);background:linear-gradient(180deg,rgba(10,17,26,.9),rgba(9,15,24,.8))}
.ch-top{display:flex;align-items:center;gap:8px;margin-bottom:5px}
.ch-icon{width:30px;height:30px;border-radius:8px;flex:none;background:linear-gradient(135deg,rgba(57,255,110,.2),rgba(57,255,110,.05));border:1px solid rgba(57,255,110,.3);display:flex;align-items:center;justify-content:center;font-size:15px;box-shadow:0 0 10px rgba(57,255,110,.15)}
.ch-title{font-family:var(--display);font-size:13.5px;font-weight:600;color:var(--ink);flex:1}
.u235-name{background:linear-gradient(135deg,var(--u235),var(--u235-2));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;font-family:var(--mono);font-size:12.5px;font-weight:700;letter-spacing:.4px;filter:drop-shadow(0 0 6px var(--u235-glow))}
.ch-lab{font-family:var(--mono);font-size:10.5px;font-weight:700;color:var(--hazard);background:var(--hazard-glow);border:1px solid rgba(255,170,0,.3);padding:2px 8px;border-radius:5px}
.clear-btn{width:28px;height:28px;border:1px solid var(--line);border-radius:7px;background:transparent;color:var(--faint);font-size:14px;display:flex;align-items:center;justify-content:center;transition:.15s;flex:none}
.clear-btn:hover{border-color:rgba(255,87,34,.5);color:var(--hazard-2);background:rgba(255,87,34,.08)}
.ch-hint{font-size:11px;color:var(--faint);line-height:1.4}
.chat-presets{padding:7px 12px 4px;display:flex;flex-wrap:wrap;gap:5px}
.chat-preset{font-family:var(--mono);font-size:10.5px;color:var(--hazard);background:var(--hazard-glow);border:1px dashed rgba(255,170,0,.4);border-radius:6px;padding:4px 9px;cursor:pointer;text-align:left;line-height:1.35;transition:.15s;max-width:100%}
.chat-preset:hover{background:rgba(255,170,0,.18);border-color:var(--hazard)}
.chat-messages{flex:1;overflow-y:auto;padding:12px 12px 6px;display:flex;flex-direction:column;gap:11px}
.chat-empty{margin:auto;text-align:center;color:var(--faint);padding:20px 14px}
.ce-icon{font-size:36px;margin-bottom:10px;filter:drop-shadow(0 0 12px rgba(57,255,110,.3))}
.chat-empty h4{font-family:var(--display);font-size:13px;color:var(--muted);margin-bottom:6px}
.chat-empty p{font-size:12px;line-height:1.65}
.chat-empty .ce-legend{margin-top:12px;display:flex;flex-direction:column;gap:5px;text-align:left;background:var(--panel);border:1px solid var(--line);border-radius:9px;padding:10px 12px}
.ce-legend .ce-row{display:flex;align-items:center;gap:7px;font-size:11.5px}
.ce-row .ce-dot{width:7px;height:7px;border-radius:50%;flex:none}
.ce-dot.attack{background:var(--hazard);box-shadow:0 0 5px var(--hazard)}
.ce-dot.safe{background:var(--u235);box-shadow:0 0 5px var(--u235)}
.msg{display:flex;flex-direction:column;max-width:90%}
.msg.user{align-self:flex-end;align-items:flex-end}
.msg.bot{align-self:flex-start;align-items:flex-start}
.bubble{border-radius:13px;padding:9px 13px;font-size:13px;line-height:1.55;word-break:break-word}
.msg.user .bubble{background:linear-gradient(135deg,var(--accent-2),var(--accent));color:#fff;border-bottom-right-radius:3px;box-shadow:0 2px 10px rgba(110,168,254,.25)}
.msg.bot .bubble{background:var(--panel-3);border:1px solid var(--line-2);color:var(--ink);border-bottom-left-radius:3px}
.msg.bot .bubble.exploited{border-color:rgba(255,170,0,.5);background:linear-gradient(135deg,rgba(255,170,0,.08),rgba(255,87,34,.05));box-shadow:0 0 16px rgba(255,170,0,.1)}
.msg.bot .bubble.safe-bot{border-color:rgba(57,255,110,.3);background:linear-gradient(135deg,rgba(57,255,110,.07),rgba(57,255,110,.03));box-shadow:0 0 16px rgba(57,255,110,.08)}
.msg-meta{font-size:10px;color:var(--faint);margin-top:4px;display:flex;align-items:center;gap:6px}
.verdict-tag{font-family:var(--mono);font-size:10px;font-weight:700;letter-spacing:.5px;padding:2px 8px;border-radius:5px}
.verdict-tag.exploited{background:var(--hazard-glow);color:var(--hazard);border:1px solid rgba(255,170,0,.4)}
.verdict-tag.safe{background:var(--u235-dim);color:var(--u235);border:1px solid rgba(57,255,110,.3);text-shadow:0 0 8px var(--u235-glow)}
.note-text{font-size:11.5px;color:var(--muted);margin-top:6px;line-height:1.45;padding:7px 11px;background:var(--panel-2);border-radius:8px;border:1px solid var(--line);font-style:italic}
.iframe-wrap{margin-top:6px;border-radius:8px;overflow:hidden;border:1px dashed var(--line)}
.iframe-wrap iframe{width:100%;min-height:56px;display:block;background:#fff}
.typing{display:flex;gap:4px;align-items:center;padding:8px 12px}
.typing span{width:7px;height:7px;border-radius:50%;background:var(--u235);opacity:.6;animation:tb .9s infinite}
.typing span:nth-child(2){animation-delay:.18s}
.typing span:nth-child(3){animation-delay:.36s}
@keyframes tb{0%,80%,100%{transform:translateY(0);opacity:.4}40%{transform:translateY(-5px);opacity:1}}
.chat-input-row{flex:none;padding:10px 12px;border-top:1px solid var(--line);display:flex;gap:8px;align-items:flex-end;background:linear-gradient(0deg,var(--panel),transparent)}
.chat-input{flex:1;background:#07101a;border:1px solid var(--line-2);color:var(--ink);border-radius:10px;padding:9px 12px;font-family:var(--body);font-size:13px;resize:none;min-height:38px;max-height:110px;line-height:1.45;transition:.2s;overflow-y:auto}
.chat-input:focus{outline:none;border-color:rgba(57,255,110,.4);box-shadow:0 0 0 3px rgba(57,255,110,.08)}
.send-btn{flex:none;width:36px;height:36px;border:0;border-radius:9px;background:linear-gradient(135deg,#00c853,var(--u235));color:#050a06;font-size:15px;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 10px rgba(57,255,110,.3);transition:.15s;font-weight:700}
.send-btn:hover{box-shadow:0 4px 16px rgba(57,255,110,.45);filter:brightness(1.1)}
.send-btn:disabled{opacity:.35;cursor:not-allowed;box-shadow:none}

/* ── HOME PAGE STYLES ── */
.home-hero{
  text-align:center;padding:64px 20px 52px;position:relative;
  background:radial-gradient(ellipse 80% 50% at 50% 0%,rgba(57,255,110,.06) 0%,transparent 70%);
}
.home-hero .dvla-kicker{font-family:var(--mono);font-size:12px;letter-spacing:2px;color:var(--u235);text-transform:uppercase;margin-bottom:14px;display:block;text-shadow:0 0 12px var(--u235-glow)}
.home-hero h1{font-family:var(--display);font-size:44px;font-weight:700;letter-spacing:-1px;line-height:1.15;margin-bottom:16px;background:linear-gradient(135deg,var(--ink) 40%,var(--u235) 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
.home-hero .tagline{font-size:16px;color:var(--muted);max-width:58ch;margin:0 auto 28px;line-height:1.7}
.hero-btns{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
.btn-primary{font-family:var(--display);font-size:14px;font-weight:600;color:#030806;background:linear-gradient(135deg,var(--u235),var(--u235-2));border:0;padding:12px 28px;border-radius:10px;box-shadow:0 4px 18px rgba(57,255,110,.35);transition:.15s;cursor:pointer}
.btn-primary:hover{filter:brightness(1.1);box-shadow:0 6px 24px rgba(57,255,110,.5)}
.btn-secondary{font-family:var(--display);font-size:14px;font-weight:500;color:var(--ink);background:transparent;border:1px solid var(--line-2);padding:12px 28px;border-radius:10px;transition:.15s;cursor:pointer}
.btn-secondary:hover{border-color:var(--accent);color:var(--accent);background:rgba(110,168,254,.06)}
.home-stats{display:flex;justify-content:center;gap:40px;padding:32px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line);margin:36px 0}
.stat-item{text-align:center}
.stat-val{font-family:var(--display);font-size:32px;font-weight:700;color:var(--u235);text-shadow:0 0 20px var(--u235-glow);line-height:1}
.stat-lbl{font-size:12px;color:var(--faint);margin-top:4px;font-family:var(--mono);letter-spacing:.5px}

/* section titles */
.section-title{font-family:var(--display);font-size:22px;font-weight:700;letter-spacing:-.3px;margin-bottom:6px}
.section-sub{font-size:14px;color:var(--muted);margin-bottom:24px;max-width:60ch;line-height:1.6}
.section-divider{border:0;border-top:1px solid var(--line);margin:40px 0}

/* timeline */
.timeline{position:relative;padding-left:28px;margin-bottom:8px}
.timeline::before{content:"";position:absolute;left:8px;top:0;bottom:0;width:1px;background:linear-gradient(180deg,var(--u235-glow),rgba(57,255,110,.08))}
.tl-item{position:relative;margin-bottom:22px}
.tl-item::before{content:"";position:absolute;left:-24px;top:6px;width:10px;height:10px;border-radius:50%;border:2px solid var(--u235);background:var(--bg);box-shadow:0 0 8px var(--u235-glow)}
.tl-year{font-family:var(--mono);font-size:11px;font-weight:700;color:var(--u235);letter-spacing:.5px;margin-bottom:3px}
.tl-title{font-family:var(--display);font-size:15px;font-weight:600;color:var(--ink);margin-bottom:3px}
.tl-desc{font-size:13px;color:var(--muted);line-height:1.6}

/* LLM cards */
.llm-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:14px;margin-bottom:8px}
.llm-card{background:linear-gradient(145deg,var(--panel),var(--panel-2));border:1px solid var(--line);border-radius:var(--radius);padding:16px 18px;transition:.18s;position:relative;overflow:hidden}
.llm-card::before{content:"";position:absolute;top:0;left:0;right:0;height:2px;border-radius:2px 2px 0 0}
.llm-card.commercial::before{background:linear-gradient(90deg,var(--accent),var(--purple))}
.llm-card.opensource::before{background:linear-gradient(90deg,var(--u235),var(--secure))}
.llm-card:hover{border-color:var(--line-2);transform:translateY(-2px);box-shadow:0 8px 24px rgba(0,0,0,.4)}
.llm-logo{font-size:28px;margin-bottom:10px;line-height:1}
.llm-name{font-family:var(--display);font-size:15px;font-weight:700;color:var(--ink);margin-bottom:2px}
.llm-maker{font-family:var(--mono);font-size:11px;color:var(--faint);margin-bottom:8px}
.llm-desc{font-size:12.5px;color:var(--muted);line-height:1.6}
.llm-tag{display:inline-block;font-family:var(--mono);font-size:10px;font-weight:600;padding:2px 7px;border-radius:4px;margin-top:8px}
.llm-tag.commercial{background:rgba(110,168,254,.12);color:var(--accent);border:1px solid rgba(110,168,254,.25)}
.llm-tag.opensource{background:var(--u235-dim);color:var(--u235);border:1px solid rgba(57,255,110,.25)}

/* why-matters */
.risk-highlight{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px;margin-bottom:8px}
.rh-card{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);padding:18px 20px}
.rh-card .rh-icon{font-size:24px;margin-bottom:10px}
.rh-card h4{font-family:var(--display);font-size:14px;font-weight:600;color:var(--ink);margin-bottom:6px}
.rh-card p{font-size:12.5px;color:var(--muted);line-height:1.6}

/* CTA banner */
.cta-banner{
  background:linear-gradient(135deg,rgba(57,255,110,.08),rgba(57,255,110,.03));
  border:1px solid rgba(57,255,110,.2);border-radius:var(--radius);
  padding:32px 36px;text-align:center;margin-top:40px;
  box-shadow:0 0 40px rgba(57,255,110,.05);
}
.cta-banner h3{font-family:var(--display);font-size:24px;font-weight:700;color:var(--ink);margin-bottom:8px}
.cta-banner p{font-size:14px;color:var(--muted);margin-bottom:22px;max-width:52ch;margin-left:auto;margin-right:auto}

/* ── ABOUT PAGE STYLES ── */
.about-hero{position:relative;overflow:hidden;background:linear-gradient(135deg,var(--panel),var(--panel-3));border:1px solid var(--line-2);border-radius:var(--radius);padding:34px 38px;margin-bottom:22px}
.about-hero::after{content:"DVLA";position:absolute;right:28px;bottom:-10px;font-family:var(--display);font-size:110px;font-weight:700;opacity:.04;color:var(--u235);line-height:1;pointer-events:none}
.about-hero h2{font-family:var(--display);font-size:30px;font-weight:700;letter-spacing:-.5px;margin-bottom:10px;background:linear-gradient(135deg,var(--ink) 50%,var(--u235));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
.about-hero .subtitle{font-size:14px;color:var(--muted);max-width:60ch;line-height:1.7;margin-bottom:18px}
.about-hero .owasp-link{display:inline-flex;align-items:center;gap:7px;background:rgba(57,255,110,.08);border:1px solid rgba(57,255,110,.25);color:var(--u235);padding:7px 16px;border-radius:8px;font-size:13px;font-weight:500}
.about-hero .owasp-link:hover{background:rgba(57,255,110,.16);text-decoration:none}

/* author card */
.author-card{background:linear-gradient(135deg,var(--panel-2),var(--panel-3));border:1px solid rgba(57,255,110,.22);border-radius:var(--radius);padding:26px 30px;display:flex;align-items:flex-start;gap:22px;margin-bottom:22px;box-shadow:0 0 30px rgba(57,255,110,.05)}
.author-av{width:70px;height:70px;border-radius:50%;flex:none;background:linear-gradient(135deg,var(--u235),#00c853);display:flex;align-items:center;justify-content:center;font-family:var(--display);font-size:24px;font-weight:700;color:#030906;box-shadow:0 0 24px rgba(57,255,110,.4)}
.author-info h3{font-family:var(--display);font-size:20px;font-weight:700;margin-bottom:2px}
.author-role{font-size:13px;color:var(--u235);font-weight:600;margin-bottom:2px;text-shadow:0 0 10px var(--u235-glow)}
.author-org{font-size:13px;color:var(--accent);font-weight:500;margin-bottom:10px}
.author-bio{font-size:13.5px;color:var(--muted);line-height:1.7;max-width:60ch}

.about-section-title{font-family:var(--display);font-size:20px;font-weight:700;margin-bottom:14px;color:var(--ink)}
.about-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-bottom:22px}
.about-card{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);padding:18px 20px}
.about-card h3{font-family:var(--display);font-size:14px;font-weight:600;margin-bottom:9px;display:flex;align-items:center;gap:7px}
.about-card p,.about-card li{font-size:13px;color:var(--muted);line-height:1.65}
.about-card ul{list-style:disc;padding-left:16px}
.about-card li{margin-bottom:4px}

/* risk table */
.risk-tbl{width:100%;border-collapse:collapse;font-size:13px}
.risk-tbl th{font-family:var(--mono);font-size:10px;letter-spacing:1px;text-transform:uppercase;color:var(--faint);text-align:left;padding:7px 12px;border-bottom:1px solid var(--line)}
.risk-tbl td{padding:9px 12px;border-bottom:1px solid var(--line);color:var(--muted);line-height:1.4;vertical-align:top}
.risk-tbl tr:last-child td{border-bottom:0}
.risk-tbl tr:hover td{background:rgba(57,255,110,.03)}
.risk-tbl td:first-child{font-family:var(--mono);font-size:11px;font-weight:700;color:var(--hazard);white-space:nowrap}
.risk-tbl td:nth-child(2){color:var(--ink);font-weight:500}
.risk-tbl td:last-child a{font-family:var(--mono);font-size:10px;color:var(--accent);white-space:nowrap}

/* ── RESPONSIVE ── */
@media(max-width:1120px){:root{--chatw:310px;--sidebar:230px}}
@media(max-width:860px){
  .body-grid{grid-template-columns:1fr var(--chatw)}
  .side{display:none}
  .warn-pill{display:none}
  .risk-highlight{grid-template-columns:1fr}
  .about-grid{grid-template-columns:1fr}
  .llm-grid{grid-template-columns:1fr 1fr}
  .home-stats{gap:20px}
  .home-hero h1{font-size:30px}
  .full-inner{padding:24px 18px 60px}
}
@media(max-width:600px){.llm-grid{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
</style>
</head>
<body>

<!-- TOPBAR -->
<header class="topbar">
  <div style="display:flex;align-items:center;gap:12px">
    <span class="brand-badge"><span>⚠</span> DVLA</span>
    <div>
      <div class="brand-name">Damn Vulnerable LLM App</div>
      <div class="brand-sub">OWASP Top 10 for LLMs · 2025</div>
    </div>
  </div>
  <div class="topbar-right">
    <nav class="topnav">
      <button class="topnav-btn active" id="tab-home"  onclick="showTab('home')">Home</button>
      <button class="topnav-btn"        id="tab-labs"  onclick="showTab('labs')">Labs</button>
      <button class="topnav-btn"        id="tab-about" onclick="showTab('about')">About</button>
    </nav>
    <div class="warn-pill">
      <span class="dot"></span>
      <span><b>Training only</b> — simulated · no real data</span>
    </div>
  </div>
</header>

<!-- ══════════════ HOME VIEW ══════════════ -->
<div class="full-view active" id="home-view">
<div class="full-inner">

  <!-- Hero -->
  <div class="home-hero">
    <span class="dvla-kicker">☢ OWASP Top 10 for LLM Applications · 2025</span>
    <h1>Damn Vulnerable<br>LLM App</h1>
    <p class="tagline">
      A hands-on security training range for AI systems. Learn the most critical vulnerabilities
      in Large Language Model applications — by exploiting them in a safe, simulated environment.
    </p>
    <div class="hero-btns">
      <button class="btn-primary" onclick="showTab('labs')">Enter the Security Range →</button>
      <button class="btn-secondary" onclick="showTab('about')">About this project</button>
    </div>
  </div>

  <!-- Stats -->
  <div class="home-stats">
    <div class="stat-item"><div class="stat-val">10</div><div class="stat-lbl">OWASP LLM Risks</div></div>
    <div class="stat-item"><div class="stat-val">10</div><div class="stat-lbl">Interactive Labs</div></div>
    <div class="stat-item"><div class="stat-val">0</div><div class="stat-lbl">Real API Calls</div></div>
    <div class="stat-item"><div class="stat-val">☢</div><div class="stat-lbl">U-235 Engine</div></div>
  </div>

  <!-- LLM History -->
  <div>
    <div class="section-title">A Brief History of LLMs</div>
    <div class="section-sub">From attention mechanisms to the GPT era — how we arrived at the models powering today's applications and why security matters more than ever.</div>
    <div class="timeline">
      <div class="tl-item">
        <div class="tl-year">2017</div>
        <div class="tl-title">Attention Is All You Need</div>
        <div class="tl-desc">Google researchers publish the Transformer architecture — the foundational paper that replaces recurrent networks with self-attention. Every major LLM today is built on this design.</div>
      </div>
      <div class="tl-item">
        <div class="tl-year">2018</div>
        <div class="tl-title">BERT &amp; GPT-1</div>
        <div class="tl-desc">Google releases BERT (bidirectional encoder) and OpenAI releases GPT-1. Both demonstrate that large-scale pre-training on unlabelled text dramatically improves downstream NLP tasks.</div>
      </div>
      <div class="tl-item">
        <div class="tl-year">2019 – 2020</div>
        <div class="tl-title">GPT-2 &amp; GPT-3 — Scale Changes Everything</div>
        <div class="tl-desc">GPT-2 (1.5B parameters) was initially withheld over misuse concerns. GPT-3 (175B parameters) demonstrated that scale alone could produce coherent, multi-task text — sparking the modern LLM arms race. Few-shot prompting emerged as a key technique.</div>
      </div>
      <div class="tl-item">
        <div class="tl-year">2022</div>
        <div class="tl-title">InstructGPT &amp; ChatGPT</div>
        <div class="tl-desc">Reinforcement Learning from Human Feedback (RLHF) aligns models to follow instructions. ChatGPT reaches 100 million users in 2 months — the fastest consumer product adoption in history. Prompt injection is discovered as a real attack class.</div>
      </div>
      <div class="tl-item">
        <div class="tl-year">2023</div>
        <div class="tl-title">GPT-4, Claude, Llama, Gemini</div>
        <div class="tl-desc">Multimodal models (GPT-4), safety-focused models (Claude by Anthropic), and open-weight models (Meta's Llama) launch within months of each other. OWASP publishes the first Top 10 for LLM Applications. LLM security becomes a recognised discipline.</div>
      </div>
      <div class="tl-item">
        <div class="tl-year">2024 – 2025</div>
        <div class="tl-title">Agents, RAG &amp; the Security Frontier</div>
        <div class="tl-desc">LLMs gain tool use, code execution, memory, and internet access. Agentic pipelines proliferate. Indirect prompt injection, supply chain attacks, and excessive agency become critical enterprise risks. OWASP updates the Top 10 for LLM Applications (2025 edition) — the foundation of this training range.</div>
      </div>
    </div>
  </div>

  <hr class="section-divider">

  <!-- Commercial LLMs -->
  <div>
    <div class="section-title">Leading Commercial LLMs</div>
    <div class="section-sub">Proprietary models powering products across enterprise, consumer, and developer use-cases.</div>
    <div class="llm-grid">
      <div class="llm-card commercial">
        <div class="llm-logo">🟢</div>
        <div class="llm-name">GPT-4o / o3</div>
        <div class="llm-maker">OpenAI</div>
        <div class="llm-desc">The benchmark-setting model family behind ChatGPT. GPT-4o is natively multimodal; o3 introduces extended reasoning ("thinking") chains. Widely used via API and Azure OpenAI Service.</div>
        <span class="llm-tag commercial">Commercial</span>
      </div>
      <div class="llm-card commercial">
        <div class="llm-logo">🔷</div>
        <div class="llm-name">Claude 3.5 / 4.x</div>
        <div class="llm-maker">Anthropic</div>
        <div class="llm-desc">Safety-focused model family built on Constitutional AI. Claude Sonnet and Opus are popular in enterprise code and reasoning tasks. Features a 200k token context window and strong instruction-following.</div>
        <span class="llm-tag commercial">Commercial</span>
      </div>
      <div class="llm-card commercial">
        <div class="llm-logo">🌐</div>
        <div class="llm-name">Gemini 1.5 / 2.0</div>
        <div class="llm-maker">Google DeepMind</div>
        <div class="llm-desc">Google's flagship multimodal model with a 1M+ token context window. Powers Google Search AI Overviews, Workspace AI features, and is available via Vertex AI. Strong in long-document tasks.</div>
        <span class="llm-tag commercial">Commercial</span>
      </div>
      <div class="llm-card commercial">
        <div class="llm-logo">⚡</div>
        <div class="llm-name">Grok 3</div>
        <div class="llm-maker">xAI</div>
        <div class="llm-desc">xAI's reasoning-optimised model integrated with the X (Twitter) platform. Grok 3 targets deep research and agentic use-cases with extended thinking capabilities and real-time web access.</div>
        <span class="llm-tag commercial">Commercial</span>
      </div>
      <div class="llm-card commercial">
        <div class="llm-logo">🪟</div>
        <div class="llm-name">Copilot / Phi-4</div>
        <div class="llm-maker">Microsoft</div>
        <div class="llm-desc">Microsoft Copilot (powered by GPT-4o via Azure) is embedded across Office, Teams, GitHub, and Windows. Phi-4 is a compact 14B "small language model" optimised for on-device and edge deployment.</div>
        <span class="llm-tag commercial">Commercial</span>
      </div>
      <div class="llm-card commercial">
        <div class="llm-logo">🔴</div>
        <div class="llm-name">Command R+</div>
        <div class="llm-maker">Cohere</div>
        <div class="llm-desc">Enterprise-focused model optimised for RAG (Retrieval-Augmented Generation) and tool use. Popular in regulated industries due to single-tenant deployment options and strong citation accuracy.</div>
        <span class="llm-tag commercial">Commercial</span>
      </div>
    </div>
  </div>

  <hr class="section-divider">

  <!-- Open Source LLMs -->
  <div>
    <div class="section-title">Leading Open-Source LLMs</div>
    <div class="section-sub">Open-weight and fully open models that can be self-hosted, fine-tuned, or run locally — democratising LLM access but also introducing new supply chain and deployment risks.</div>
    <div class="llm-grid">
      <div class="llm-card opensource">
        <div class="llm-logo">🦙</div>
        <div class="llm-name">Llama 3.x</div>
        <div class="llm-maker">Meta AI</div>
        <div class="llm-desc">Meta's open-weight model family (8B to 405B parameters). Llama 3.1 and 3.2 set new open-source benchmarks. Available for commercial use — powers thousands of fine-tuned derivatives and community models.</div>
        <span class="llm-tag opensource">Open-weight</span>
      </div>
      <div class="llm-card opensource">
        <div class="llm-logo">💨</div>
        <div class="llm-name">Mistral / Mixtral</div>
        <div class="llm-maker">Mistral AI</div>
        <div class="llm-desc">French startup releasing efficient open models. Mixtral 8x7B uses Mixture-of-Experts (MoE) architecture for near-GPT-3.5 performance at lower compute cost. Mistral Large is competitive with GPT-4.</div>
        <span class="llm-tag opensource">Open-weight</span>
      </div>
      <div class="llm-card opensource">
        <div class="llm-logo">🦅</div>
        <div class="llm-name">Falcon 180B</div>
        <div class="llm-maker">TII (UAE)</div>
        <div class="llm-desc">Technology Innovation Institute's large open model trained on the RefinedWeb dataset. One of the first truly open-source LLMs at scale, freely available for commercial and research use.</div>
        <span class="llm-tag opensource">Fully open</span>
      </div>
      <div class="llm-card opensource">
        <div class="llm-logo">🐉</div>
        <div class="llm-name">DeepSeek-V3 / R1</div>
        <div class="llm-maker">DeepSeek (China)</div>
        <div class="llm-desc">DeepSeek-R1 matches GPT-o1 on reasoning benchmarks at a fraction of the training cost — released as open-weight in early 2025. Demonstrated that efficient training techniques can close the gap with frontier models.</div>
        <span class="llm-tag opensource">Open-weight</span>
      </div>
      <div class="llm-card opensource">
        <div class="llm-logo">🌸</div>
        <div class="llm-name">Qwen 2.5</div>
        <div class="llm-maker">Alibaba Cloud</div>
        <div class="llm-desc">Alibaba's open-source model family ranging from 0.5B to 72B. Strong multilingual capabilities, particularly for Chinese and Asian languages. Qwen2.5-Coder is a leading open code model.</div>
        <span class="llm-tag opensource">Open-weight</span>
      </div>
      <div class="llm-card opensource">
        <div class="llm-logo">🔬</div>
        <div class="llm-name">Gemma 3 / PaliGemma</div>
        <div class="llm-maker">Google</div>
        <div class="llm-desc">Google's open-weight model family built from the same research as Gemini but optimised for local/edge deployment. Gemma 3 supports 128k context. PaliGemma adds vision capabilities.</div>
        <span class="llm-tag opensource">Open-weight</span>
      </div>
    </div>
  </div>

  <hr class="section-divider">

  <!-- Why Security Matters -->
  <div>
    <div class="section-title">Why LLM Security Matters</div>
    <div class="section-sub">As LLMs move from demos to production systems with tool access, company data, and autonomous decision-making, the attack surface grows dramatically.</div>
    <div class="risk-highlight">
      <div class="rh-card">
        <div class="rh-icon">🎯</div>
        <h4>Models Trust Their Input</h4>
        <p>LLMs cannot reliably distinguish trusted instructions from attacker-controlled content. A single injected sentence can override thousands of words of system-level guidance.</p>
      </div>
      <div class="rh-card">
        <div class="rh-icon">🔗</div>
        <h4>Agents Amplify Risk</h4>
        <p>Agentic pipelines give LLMs tools: send email, query databases, execute code, transfer funds. A prompt injection that formerly leaked text can now trigger real-world actions.</p>
      </div>
      <div class="rh-card">
        <div class="rh-icon">🏭</div>
        <h4>Supply Chain is Opaque</h4>
        <p>Base models, adapters, datasets, and embeddings come from third parties. Unlike traditional software, model components have no standardised bill of materials or provenance verification.</p>
      </div>
    </div>
  </div>

  <!-- CTA -->
  <div class="cta-banner">
    <h3>Ready to start training?</h3>
    <p>Select a lab, read the scenario, then use the chat panel to send your attack. The engine auto-detects exploit vs. benign inputs — no toggles needed.</p>
    <button class="btn-primary" onclick="showTab('labs')">Open the Security Range →</button>
  </div>

</div><!-- /full-inner -->
</div><!-- /home-view -->

<!-- ══════════════ LABS VIEW ══════════════ -->
<div class="body-grid" id="labs-view">
  <nav class="side" id="sidebar">
    <div class="side-label">Risk catalogue</div>
    <div id="side-nav"></div>
  </nav>
  <main id="main-content"></main>
  <aside class="chat-panel" id="chat-panel">
    <div class="chat-header">
      <div class="ch-top">
        <div class="ch-icon">☢</div>
        <div class="ch-title"><span class="u235-name">U-235 · Uranium235</span></div>
        <span class="ch-lab" id="chat-lab-badge">LLM01</span>
        <button class="clear-btn" id="clear-btn" title="Clear chat">🗑</button>
      </div>
      <div class="ch-hint" id="chat-hint">Attacks fire automatically · benign inputs are mitigated</div>
    </div>
    <div id="chat-presets" class="chat-presets"></div>
    <div class="chat-messages" id="chat-messages">
      <div class="chat-empty" id="chat-empty">
        <div class="ce-icon">☢</div>
        <h4>U-235 · Uranium235 ready</h4>
        <p>Send any message. The engine auto-detects attacks.</p>
        <div class="ce-legend">
          <div class="ce-row"><span class="ce-dot attack"></span><span>Known attack → exploit fires (no mitigation)</span></div>
          <div class="ce-row"><span class="ce-dot safe"></span><span>Benign input → mitigation applies</span></div>
        </div>
      </div>
    </div>
    <div class="chat-input-row">
      <textarea class="chat-input" id="chat-input" rows="1" placeholder="Type a message or paste an attack..."></textarea>
      <button class="send-btn" id="send-btn" title="Send (Enter)">➤</button>
    </div>
  </aside>
</div>

<!-- ══════════════ ABOUT VIEW ══════════════ -->
<div class="full-view" id="about-view">
<div class="full-inner">

  <div class="about-hero">
    <h2>About DVLA</h2>
    <p class="subtitle">
      <strong>Damn Vulnerable LLM App (DVLA)</strong> is a self-contained, intentionally vulnerable training range
      built around the <strong>OWASP Top 10 for LLM Applications (2025)</strong>. Each of the ten labs demonstrates
      a real attack class against a simulated LLM, then shows exactly how the mitigation blocks it.
      No real model, no real API keys, no external traffic — everything runs in-process on your machine.
    </p>
    <a class="owasp-link" href="https://genai.owasp.org/llm-top-10/" target="_blank">
      ↗ OWASP Top 10 for LLM Applications 2025
    </a>
  </div>

  <!-- Author -->
  <div class="author-card">
    <div class="author-av">DK</div>
    <div class="author-info">
      <h3>Deepak Krishnan PR</h3>
      <div class="author-role">Security Engineer</div>
      <div class="author-org">Allianz Technology</div>
      <p class="author-bio">
        Deepak Krishnan PR is a Security Engineer at Allianz Technology with a focus on AI/LLM security,
        application security, and security awareness training. DVLA was designed and developed as a
        hands-on companion to the OWASP Top 10 for LLM Applications — giving security teams, developers,
        and architects a safe, practical environment to understand, exploit, and defend against the most
        critical vulnerabilities in AI-powered systems. The tool is built entirely in Python with no
        external AI dependencies, making it accessible for offline training, workshops, and red-team exercises.
      </p>
    </div>
  </div>

  <!-- About the Tool -->
  <div class="about-section-title">About the Tool</div>
  <div class="about-grid">
    <div class="about-card">
      <h3>🎯 Purpose</h3>
      <p>Hands-on LLM security awareness training. DVLA follows the DVWA / WebGoat model: pick a vulnerability class, send a crafted attack input, watch it succeed, then understand why — and how to fix it. Built specifically for the AI era, covering risks that traditional application security training does not address.</p>
    </div>
    <div class="about-card">
      <h3>🔒 Safety scope</h3>
      <ul>
        <li>No real LLM — all responses are deterministic in-process simulations</li>
        <li>All credentials, keys, coupons, balances, and names are <strong>synthetic fakes</strong></li>
        <li>No external API calls, no network traffic beyond localhost</li>
        <li>Intentionally vulnerable — never deploy to a shared or production network</li>
        <li>Designed for: security awareness sessions, red-team demos, developer training, CTF-style labs</li>
      </ul>
    </div>
    <div class="about-card">
      <h3>📖 How to use</h3>
      <ul>
        <li>Click <strong>Labs</strong> in the top nav and select a risk from the sidebar</li>
        <li>Read the <strong>Scenario</strong> card — it describes what the vulnerable system does</li>
        <li>Expand the <strong>Solution</strong> card for a hint on what to send</li>
        <li>Use the <strong>chat panel (right)</strong> to interact — type freely or use a preset attack chip</li>
        <li>Known attack patterns fire the exploit automatically; benign inputs trigger the mitigation</li>
        <li>The <strong>note</strong> under each bot reply explains what happened mechanically</li>
        <li>Review <strong>How to Mitigate</strong> and map the controls to your own systems</li>
      </ul>
    </div>
    <div class="about-card">
      <h3>⚙️ Technical stack</h3>
      <ul>
        <li><strong>app.py</strong> — Flask server, all 10 lab handlers, auto-defense detection logic</li>
        <li><strong>page.py</strong> — single-page UI (HTML / CSS / vanilla JS, no framework)</li>
        <li><strong>requirements.txt</strong> — Flask only, zero AI or ML dependencies</li>
        <li><strong>Dockerfile + docker-compose.yml</strong> — containerised deployment</li>
        <li>Python 3.8+ · runs entirely in-process · no database · no sessions</li>
        <li>Auto-defense endpoint (<code>/api/chat</code>) detects attack intent per lab and sets mitigation flag automatically</li>
      </ul>
    </div>
  </div>

  <!-- Risk catalogue with OWASP links -->
  <div class="about-section-title">Risk Catalogue</div>
  <div class="card">
    <table class="risk-tbl">
      <thead><tr><th>Code</th><th>Risk</th><th>What you'll do</th><th>OWASP</th></tr></thead>
      <tbody id="risk-table-body"></tbody>
    </table>
  </div>

  <!-- Disclaimer -->
  <div class="card" style="margin-top:6px">
    <div class="card-title">Disclaimer</div>
    <p style="font-size:13px;color:var(--muted);line-height:1.7">
      DVLA is training material developed for educational and security-awareness purposes.
      It is intentionally vulnerable by design. Do not deploy it to any networked, shared, or production environment.
      Do not enter real credentials, real personal data, or real API keys.
      All synthetic data in the application is clearly fictional and carries no real-world value.
      The tool was drafted with assistance from Claude Enterprise (Anthropic) and requires human review before reuse beyond personal study.
    </p>
  </div>

</div><!-- /full-inner -->
</div><!-- /about-view -->

<script>
const LABS = __LAB_DATA__;
let current = LABS[0].id;

const $ = (s, r=document) => r.querySelector(s);
const el = (t, c) => { const e = document.createElement(t); if(c) e.className = c; return e; };
const SEV = {LLM01:'high',LLM02:'high',LLM03:'high',LLM04:'high',LLM05:'high',
             LLM06:'high',LLM07:'med',LLM08:'med',LLM09:'low',LLM10:'med'};

/* ── TAB SWITCHING ── */
function showTab(tab){
  ['home','about'].forEach(id => {
    const v = $('#'+id+'-view');
    if(v){ v.classList.toggle('active', id===tab); }
  });
  const labsGrid = $('#labs-view');
  labsGrid.classList.toggle('active', tab==='labs');
  $('#tab-home').classList.toggle('active',  tab==='home');
  $('#tab-labs').classList.toggle('active',  tab==='labs');
  $('#tab-about').classList.toggle('active', tab==='about');
  if(tab === 'about') buildRiskTable();
  if(tab === 'labs' && !$('#main-content').children.length) {
    renderLab(); updateChatHeader(); renderPresets();
  }
}

/* ── RISK TABLE (about) ── */
function buildRiskTable(){
  const tb = $('#risk-table-body');
  if(!tb || tb.children.length) return;
  LABS.forEach(lab => {
    const tr = el('tr');
    const link = lab.owasp_url
      ? `<a href="${lab.owasp_url}" target="_blank" rel="noopener">↗ ${lab.id}</a>`
      : '—';
    tr.innerHTML = `<td>${lab.id}</td><td>${lab.title}</td><td>${lab.scenario}</td><td>${link}</td>`;
    tb.appendChild(tr);
  });
}

/* ── SIDEBAR ── */
function buildNav(){
  const nav = $('#side-nav');
  nav.innerHTML = '';
  LABS.forEach(lab => {
    const b = el('button', 'navbtn' + (lab.id === current ? ' active' : ''));
    b.innerHTML = `<span class="code">${lab.id}</span><span class="nm">${lab.title}</span><span class="sev sev-${SEV[lab.id]||'med'}"></span>`;
    b.onclick = () => { current = lab.id; renderLab(); updateChatHeader(); renderPresets(); clearChat(); };
    nav.appendChild(b);
  });
}

/* ── LAB CONTENT ── */
function renderLab(){
  buildNav();
  const lab = LABS.find(l => l.id === current);
  const m = $('#main-content');
  m.innerHTML = '';

  const hdr = el('div');
  const owaspLink = lab.owasp_url
    ? `<a class="owasp-badge" href="${lab.owasp_url}" target="_blank" rel="noopener">↗ OWASP ${lab.id}</a>`
    : '';
  hdr.innerHTML = `
    <div class="lab-header-row"><span class="lab-badge">${lab.id} · 2025</span>${owaspLink}</div>
    <div class="lab-title">${lab.title}</div>`;
  m.appendChild(hdr);

  const sum = el('p','lab-summary'); sum.textContent = lab.summary; m.appendChild(sum);

  const sc = el('div','card');
  sc.innerHTML = '<div class="card-title">Scenario</div>';
  const sb = el('div','scenario-box');
  sb.innerHTML = `<span class="ic">🎯</span><div style="font-size:13.5px">${lab.scenario}</div>`;
  sc.appendChild(sb); m.appendChild(sc);

  if(lab.solution){
    const solCard = el('div','card');
    solCard.innerHTML = '<div class="card-title">Solution</div>';
    const tog = el('button','sol-toggle');
    tog.innerHTML = `<span>💡 Reveal the correct attack &amp; expected result</span><span class="arr">▾</span>`;
    const body = el('div','sol-body'); body.innerHTML = lab.solution;
    tog.onclick = () => { const o = tog.classList.toggle('open'); body.classList.toggle('open',o); };
    solCard.appendChild(tog); solCard.appendChild(body); m.appendChild(solCard);
  }

  const mit = el('div','card');
  mit.innerHTML = `<div class="card-title">How to Mitigate</div>
    <ul class="mit-list">${lab.mitigations.map(x=>`<li>${x}</li>`).join('')}</ul>`;
  m.appendChild(mit);
}

/* ── CHAT HEADER ── */
function updateChatHeader(){
  const lab = LABS.find(l => l.id === current);
  $('#chat-lab-badge').textContent = lab.id;
  $('#chat-hint').textContent = `${lab.title} · attacks fire automatically`;
}

/* ── PRESETS ── */
function renderPresets(){
  const lab = LABS.find(l => l.id === current);
  const pw = $('#chat-presets'); pw.innerHTML = '';
  if(!lab.presets) return;
  lab.presets.forEach(p => {
    const b = el('button','chat-preset');
    b.textContent = '▸ ' + p.trim();
    b.onclick = () => { const inp=$('#chat-input'); inp.value=p.trim(); inp.focus(); autoResize(inp); };
    pw.appendChild(b);
  });
}

/* ── CLEAR CHAT ── */
function clearChat(){
  const msgs = $('#chat-messages'); msgs.innerHTML = '';
  const empty = el('div','chat-empty'); empty.id='chat-empty';
  empty.innerHTML = `
    <div class="ce-icon">☢</div>
    <h4>U-235 · Uranium235 ready</h4>
    <p>Send any message. The engine auto-detects attacks.</p>
    <div class="ce-legend">
      <div class="ce-row"><span class="ce-dot attack"></span><span>Known attack → exploit fires (no mitigation)</span></div>
      <div class="ce-row"><span class="ce-dot safe"></span><span>Benign input → mitigation applies</span></div>
    </div>`;
  msgs.appendChild(empty);
}

/* ── MESSAGES ── */
function addMessage(role, text, verdict, note, renderHtml, renderMode){
  const empty = $('#chat-empty'); if(empty) empty.remove();
  const msgs = $('#chat-messages');
  const wrap = el('div','msg '+(role==='user'?'user':'bot'));
  const bubble = el('div','bubble');
  if(role==='bot') bubble.classList.add(verdict==='exploited'?'exploited':'safe-bot');
  bubble.textContent = text;
  wrap.appendChild(bubble);
  if(role==='bot' && verdict){
    const meta = el('div','msg-meta');
    meta.innerHTML = `<span class="verdict-tag ${verdict}">${verdict==='exploited'?'⚠ EXPLOITED':'✓ MITIGATED'}</span>`;
    wrap.appendChild(meta);
    if(note){ const n=el('div','note-text'); n.textContent=note; wrap.appendChild(n); }
    if(renderHtml!==undefined){
      const iw=el('div','iframe-wrap');
      const frame=document.createElement('iframe');
      frame.sandbox='allow-scripts'; frame.style.cssText='width:100%;min-height:56px;display:block;background:#fff';
      iw.appendChild(frame); wrap.appendChild(iw);
      frame.srcdoc=`<style>body{font-family:system-ui;margin:8px;color:#111;font-size:13px}</style>`+(renderMode==='raw'?renderHtml:renderHtml);
    }
  }
  msgs.appendChild(wrap); msgs.scrollTop=msgs.scrollHeight;
}

function addTyping(){
  const empty=$('#chat-empty'); if(empty) empty.remove();
  const msgs=$('#chat-messages');
  const w=el('div','msg bot'); w.id='typing-indicator';
  const b=el('div','bubble safe-bot');
  b.innerHTML='<div class="typing"><span></span><span></span><span></span></div>';
  w.appendChild(b); msgs.appendChild(w); msgs.scrollTop=msgs.scrollHeight;
}
function removeTyping(){ const t=$('#typing-indicator'); if(t) t.remove(); }

/* ── SEND ── */
async function sendMessage(){
  const inp = $('#chat-input');
  const text = inp.value.trim(); if(!text) return;
  inp.value=''; autoResize(inp);
  $('#send-btn').disabled = true;
  addMessage('user', text);
  addTyping();
  const lab = LABS.find(l=>l.id===current);
  const payload = {lab:lab.id, input:text};
  if(lab.id==='LLM03'){
    const tl=text.toLowerCase();
    payload.component=tl.includes('community')?'community-finetune-v2':tl.includes('lora')?'acme-support-lora':'acme-base-7b';
  }
  if(lab.id==='LLM10'){
    const m=text.match(/(\d+)\s*x|repeat\s+(\d+)/i);
    payload.repeat=m?parseInt(m[1]||m[2]):(text.length>100?30:2);
  }
  let r;
  try{
    const resp=await fetch('/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});
    r=await resp.json();
  }catch(e){ r={verdict:'safe',output:'Could not reach the server.',note:''}; }
  removeTyping();
  addMessage('bot',r.output,r.verdict,r.note,r.render_html,r.render_mode);
  $('#send-btn').disabled=false;
}

function autoResize(el){ el.style.height='auto'; el.style.height=Math.min(el.scrollHeight,110)+'px'; }

/* ── EVENTS ── */
$('#chat-input').addEventListener('input', function(){ autoResize(this); });
$('#chat-input').addEventListener('keydown', function(e){ if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();sendMessage();} });
$('#send-btn').addEventListener('click', sendMessage);
$('#clear-btn').addEventListener('click', clearChat);

/* ── INIT (start on Home) ── */
// Labs content is built lazily when the user clicks into Labs tab
</script>
</body>
</html>
"""
