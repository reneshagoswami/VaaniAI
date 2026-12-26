import streamlit as st

st.set_page_config(page_title="Vaani AI", page_icon="🎙️", layout="centered")

# Page background and header
st.markdown("""
<style>
.stApp { background: linear-gradient(180deg, #eef5ff 0%, #f8fbff 45%, #ffffff 100%); }
header[data-testid="stHeader"] { background: transparent; }
.hero { background: linear-gradient(120deg, #1d4ed8, #4f46e5 55%, #0891b2);
        border-radius: 20px; padding: 26px 20px; text-align: center; margin-bottom: 8px;
        box-shadow: 0 10px 28px rgba(37, 99, 235, .28); }
.hero div { color: #ffffff; }
.hero .name { font-size: 38px; font-weight: 800; }
.hero .tag { font-size: 17px; font-weight: 600; }
.hero .sub { font-size: 14px; opacity: .9; margin-top: 6px; }
.hero { position: relative; overflow: hidden; background-size: 250% 250%;
        background-image: linear-gradient(120deg, #1d4ed8, #7c3aed, #db2777, #0891b2, #1d4ed8);
        animation: flow 14s ease infinite; }
.hero::before, .hero::after { content: ""; position: absolute; width: 190px; height: 190px;
        border-radius: 50%; background: rgba(255,255,255,.13); animation: float 8s ease-in-out infinite; }
.hero::before { top: -70px; left: -50px; }
.hero::after { bottom: -90px; right: -40px; animation-delay: -4s; }
.wave { display: flex; justify-content: center; align-items: center; gap: 5px; height: 46px; margin: 10px 0; }
.wave i { width: 5px; height: 40px; border-radius: 5px; background: #ffffff;
        animation: wave 1.1s ease-in-out infinite; }
.greet { position: relative; height: 40px; }
.greet span { position: absolute; left: 0; right: 0; color: #fde047; font-size: 28px; font-weight: 800;
        opacity: 0; animation: greet 16s linear infinite; }
.chips { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; margin-top: 14px; }
.chips b { background: rgba(255,255,255,.18); border: 1px solid rgba(255,255,255,.45);
        border-radius: 999px; padding: 5px 13px; font-size: 13px; color: #ffffff; }
@keyframes flow { 0%, 100% { background-position: 0% 50%; } 50% { background-position: 100% 50%; } }
@keyframes float { 50% { transform: translateY(25px) scale(1.12); } }
@keyframes wave { 0%, 100% { transform: scaleY(.2); } 50% { transform: scaleY(1); } }
@keyframes greet { 0% { opacity: 0; transform: translateY(14px); } 2%, 11% { opacity: 1; transform: none; }
        13%, 100% { opacity: 0; transform: translateY(-14px); } }
/* calm version for people who turn motion off on their device */
@media (prefers-reduced-motion: reduce) {
  .hero, .hero::before, .hero::after, .wave i, .greet span { animation: none !important; }
  .greet span:first-child { opacity: 1; }
}
[data-testid="stCaptionContainer"] p { color: #475569; text-align: center; }
</style>
<div class="hero">
<div class="name">🎙️ Vaani AI</div>
<div class="tag">Voice &amp; Language Accessibility Assistant</div>
<div class="wave" aria-hidden="true"><i style="animation-delay:-0.0s"></i><i style="animation-delay:-0.7s"></i><i style="animation-delay:-0.3s"></i><i style="animation-delay:-1.0s"></i><i style="animation-delay:-0.6s"></i><i style="animation-delay:-0.2s"></i><i style="animation-delay:-0.9s"></i><i style="animation-delay:-0.5s"></i><i style="animation-delay:-0.1s"></i><i style="animation-delay:-0.8s"></i><i style="animation-delay:-0.4s"></i><i style="animation-delay:-0.0s"></i><i style="animation-delay:-0.7s"></i><i style="animation-delay:-0.3s"></i><i style="animation-delay:-1.0s"></i><i style="animation-delay:-0.6s"></i><i style="animation-delay:-0.2s"></i><i style="animation-delay:-0.9s"></i><i style="animation-delay:-0.5s"></i><i style="animation-delay:-0.1s"></i><i style="animation-delay:-0.8s"></i><i style="animation-delay:-0.4s"></i><i style="animation-delay:-0.0s"></i><i style="animation-delay:-0.7s"></i></div>
<div class="greet" aria-hidden="true"><span style="animation-delay:0s">नमस्ते</span><span style="animation-delay:2s">ନମସ୍କାର</span><span style="animation-delay:4s">Hello</span><span style="animation-delay:6s">Bonjour</span><span style="animation-delay:8s">こんにちは</span><span style="animation-delay:10s">안녕하세요</span><span style="animation-delay:12s">வணக்கம்</span><span style="animation-delay:14s">Hola</span></div>
<div class="sub">Speak, translate and understand Indian and foreign languages</div>
<div class="chips"><b>🎤 Speak</b><b>🌐 Translate</b><b>💬 Converse</b><b>📖 Read</b><b>✨ Simplify</b></div>
</div>
""", unsafe_allow_html=True)

APP_HTML = """
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
* { box-sizing: border-box; }
body { font-family: "Segoe UI", Arial, sans-serif; margin: 0; padding: 4px; color: #1f2933; }
.card { background: #fff; border: 1px solid #e3e8ee; border-radius: 14px;
        padding: 18px; margin-bottom: 14px; box-shadow: 0 3px 12px rgba(0,0,0,.06); }
h3 { margin: 0 0 12px; }
.row { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin: 10px 0; }
select { padding: 9px; font-size: 16px; border-radius: 8px; border: 1px solid #cbd2d9; }
textarea { width: 100%; height: 120px; font-size: 17px; padding: 12px;
           border-radius: 10px; border: 1px solid #cbd2d9; resize: vertical; }
button { padding: 11px 18px; border-radius: 8px; border: none; background: #2e7d32;
         color: #fff; font-size: 15px; cursor: pointer; }
button:hover { filter: brightness(1.12); }
button:disabled { opacity: .45; cursor: not-allowed; }
button.secondary { background: #52606d; }
button.listening { animation: pulse 1.2s infinite; }
@keyframes pulse { 50% { box-shadow: 0 0 0 8px rgba(211,47,47,.25); } }
.status { margin: 8px 0 0; font-size: 14px; color: #52606d; min-height: 18px; }
button.tab { background: #e4e7eb; color: #1f2933; }
button.tab.active { background: #2e7d32; color: #fff; }
#log { max-height: 420px; overflow-y: auto; }
.bubble { padding: 10px 14px; border-radius: 12px; margin: 8px 0; max-width: 85%; }
.bubble.a { background: #e8f5e9; }
.bubble.b { background: #e3f2fd; margin-left: auto; }
.bubble small { color: #52606d; }
.bubble .result { font-size: 19px; margin: 4px 0; }
.count { font-size: 12px; color: #7b8794; text-align: right; }
/* ---------- Colour theme ---------- */
body { color: #0f2a5f; }
.card { background: linear-gradient(150deg, #dbeafe, #c7dbfd); border: 1px solid #a9c5fa;
        border-top: 6px solid #2563eb; border-radius: 18px;
        box-shadow: 0 8px 22px rgba(37,99,235,.16); }
.card + .card { border-top-color: #7c3aed; }
#talkPanel .card { border-top-color: #0891b2; }
h3 { color: #1e3a8a; }
label { font-weight: 600; }
select, textarea { background: #ffffff; color: #0f2a5f; border: 2px solid #bfd4fb; }
select:focus, textarea:focus { outline: none; border-color: #2563eb;
        box-shadow: 0 0 0 4px rgba(37,99,235,.18); }
#romanText { background: #f5f3ff; border-color: #c4b5fd; }
button { border-radius: 999px; font-weight: 600; background: linear-gradient(120deg, #2563eb, #4f46e5);
        box-shadow: 0 4px 10px rgba(37,99,235,.28); transition: transform .15s, filter .15s; }
button:hover:not(:disabled) { transform: translateY(-2px); }
button.secondary { background: #ffffff; color: #1e40af; border: 2px solid #93b4f8; box-shadow: none; }
#startBtn, #talkA { background: linear-gradient(120deg, #0d9488, #0284c7); }
#translateBtn, #talkB { background: linear-gradient(120deg, #7c3aed, #db2777); }
#startBtn.listening, #talkA.listening, #talkB.listening {
        background: linear-gradient(120deg, #dc2626, #ea580c); }
button.tab { background: #ffffff; color: #1e40af; border: 2px solid #bfd4fb; box-shadow: none; }
button.tab.active { background: linear-gradient(120deg, #1d4ed8, #4f46e5); color: #ffffff;
        border-color: transparent; }
.status, .count, .bubble small { color: #334e80; }
.bubble { box-shadow: 0 3px 10px rgba(30,58,138,.12); }
.bubble.a { background: #ffffff; border-left: 5px solid #0d9488; }
.bubble.b { background: #fdf4ff; border-right: 5px solid #a21caf; }
button.big { font-size: 20px; padding: 16px 28px; }
input[type=range] { flex: 1; min-width: 130px; accent-color: #2563eb; }
#simplePanel .card { border-top-color: #059669; }
#readPanel .card { border-top-color: #ea580c; }
#reader { border-radius: 14px; padding: 18px; min-height: 140px; max-height: 420px; overflow-y: auto;
          line-height: 1.6; white-space: pre-wrap; overflow-wrap: break-word; }
#reader.contrast { background: #000000; color: #ffe600; }
#reader.light { background: #ffffff; color: #000000; }
#reader.cream { background: #fbf1d9; color: #2b2620; }
#reader span { cursor: pointer; border-radius: 6px; }
#reader span:focus { outline: 3px solid #f97316; }
#reader span.current { background: #1d4ed8; color: #ffffff; }
.card { transition: box-shadow .25s, transform .25s; animation: rise .5s ease; }
.card:hover { box-shadow: 0 14px 32px rgba(37,99,235,.28); }
#startBtn:not(:disabled):not(.listening) { animation: glow 2.2s ease-in-out infinite; }
@keyframes rise { from { opacity: 0; transform: translateY(16px); } }
@keyframes glow { 50% { box-shadow: 0 0 0 9px rgba(13,148,136,.2); } }
@media (prefers-reduced-motion: reduce) { * { animation: none !important; transition: none !important; } }
.warn { width: 100%; background: #fff7d6; border-left: 5px solid #d97706; color: #6b3d00;
        border-radius: 8px; padding: 8px 12px; margin: 6px 0; font-size: 14px; }
.warn:empty { display: none; }
.word { background: #ffffff; border-radius: 10px; padding: 8px 12px; margin: 6px 0; }
</style>
</head>
<body>

<div class="row">
  <button class="tab active" id="tabTranslate" onclick="showTab('translate')">📝 Translator</button>
  <button class="tab" id="tabTalk" onclick="showTab('talk')">💬 Conversation</button>
  <button class="tab" id="tabRead" onclick="showTab('read')">📖 Reading</button>
  <button class="tab" id="tabSimple" onclick="showTab('simple')">✨ Simplify</button>
</div>

<div id="translatePanel">
<div class="card">
  <h3>🎤 Speak</h3>
  <div class="row">
    <label for="sourceLanguage">I am speaking</label>
    <select id="sourceLanguage"></select>
    <button class="secondary" onclick="swapLanguages()">⇄ Swap</button>
  </div>
  <div class="row">
    <button id="startBtn" onclick="startListening()">🎙️ Start Speaking</button>
    <button id="stopBtn" class="secondary" onclick="stopListening()" disabled>⏹ Stop</button>
    <button class="secondary" onclick="clearAll()">🗑 Clear</button>
  </div>
  <p class="status">🗣️ To hear the text, say <b>"speak it"</b> or <b>"बोल कर सुनाओ"</b>,
     then pause.</p>
  <div class="warn" id="warnSource"></div>
  <textarea id="speechText" dir="auto" aria-label="Your text" placeholder="Speak or type here..."
            oninput="updateCount()"></textarea>
  <div class="count" id="count">0 characters</div>
  <p class="status" id="status" aria-live="polite">Ready to listen</p>
</div>

<div class="card">
  <h3>🌐 Translate</h3>
  <div class="row">
    <label for="targetLanguage">Translate into</label>
    <select id="targetGroup" aria-label="Indian or foreign languages"
            onchange="changeGroup('targetGroup', 'targetLanguage'); showRoman()">
      <option value="indian">Indian</option>
      <option value="foreign">Foreign</option>
    </select>
    <select id="targetLanguage" onchange="showRoman()"></select>
    <button id="translateBtn" onclick="translateText()">Translate</button>
  </div>
  <div class="warn" id="warnTarget"></div>
  <textarea id="translatedText" dir="auto" aria-label="Translation"
            placeholder="Translation will appear here..."
            oninput="showRoman()"></textarea>
  <div class="row">
    <label><input type="checkbox" id="romanToggle" onchange="showRoman()" checked>
      Show in English letters</label>
  </div>
  <textarea id="romanText" aria-label="Translation in English letters" readonly
            placeholder="Translation in English letters..."></textarea>
  <div class="row">
    <button onclick="speakTranslation()">🔊 Listen</button>
    <button class="secondary" onclick="stopSpeaking()">⏹ Stop</button>
    <button class="secondary" onclick="copyTranslation()">📋 Copy</button>
  </div>
  <div class="row">
    <button class="secondary" id="checkBtn" onclick="checkTranslation()">🔁 Check translation</button>
  </div>
  <div class="status" id="backCheck"></div>
  <p class="status" id="translationStatus" aria-live="polite"></p>
</div>
</div>

<div id="talkPanel" style="display:none">
<div class="card">
  <h3>💬 Live Conversation</h3>
  <div class="row">
    <label for="langA">Person A speaks</label>
    <select id="langA"></select>
    <button id="talkA" onclick="takeTurn('A')">🎙️ A: Speak</button>
  </div>
  <div class="row">
    <label for="langB">Person B speaks</label>
    <select id="langB"></select>
    <button id="talkB" onclick="takeTurn('B')">🎙️ B: Speak</button>
  </div>
  <div class="row">
    <div class="warn" id="warnTalk"></div>
    <button class="secondary" onclick="stopTalk()">⏹ Stop</button>
    <button class="secondary" onclick="clearTalk()">🗑 Clear chat</button>
    <label><input type="checkbox" id="talkRoman" checked> Show English letters</label>
  </div>
  <p class="status" id="talkStatus" aria-live="polite">Person A or B, press your button and speak.</p>
  <div id="log"></div>
</div>
</div>

<div id="simplePanel" style="display:none">
<div class="card">
  <h3>✨ Explain, Summarize &amp; Simplify</h3>
  <textarea id="hardText" aria-label="Difficult English text"
            placeholder="Paste difficult English text here..."></textarea>
  <div class="row">
    <label for="simpleTarget">Give it to me in</label>
    <select id="simpleGroup" aria-label="Indian or foreign languages"
            onchange="changeGroup('simpleGroup', 'simpleTarget')">
      <option value="indian">Indian</option>
      <option value="foreign">Foreign</option>
    </select>
    <select id="simpleTarget"></select>
  </div>
  <div class="row">
    <button id="simplifyBtn" onclick="simplifyText('simple')">✨ Simplify</button>
    <button id="summaryBtn" onclick="simplifyText('summary')">📝 Summarize</button>
    <button onclick="explainWords()">💡 Explain words</button>
    <label for="summaryLength">Summary length</label>
    <select id="summaryLength">
      <option value="2">2 sentences</option>
      <option value="3" selected>3 sentences</option>
      <option value="5">5 sentences</option>
    </select>
  </div>
  <div class="warn" id="warnSimple"></div>
  <p class="status" id="simpleStatus" aria-live="polite">Choose English for simple English only.</p>
  <label for="simpleEnglish" id="resultLabel">Result</label>
  <textarea id="simpleEnglish" readonly></textarea>
  <p class="status" id="changedWords"></p>
  <div id="wordList"></div>
  <div id="simpleOtherBox" style="display:none">
    <label for="simpleOther" id="simpleOtherLabel"></label>
    <textarea id="simpleOther" dir="auto" readonly></textarea>
    <div id="simpleRoman" class="status"></div>
  </div>
  <div class="row">
    <button onclick="listenSimple()">🔊 Listen</button>
    <button class="secondary" onclick="window.speechSynthesis.cancel()">⏹ Stop</button>
    <button class="secondary" onclick="readSimple()">📖 Open in Reading mode</button>
  </div>
</div>
</div>

<div id="readPanel" style="display:none">
<div class="card">
  <h3>📖 Accessibility Reading Mode</h3>
  <textarea id="readInput" dir="auto" aria-label="Text to read" placeholder="Type or paste text here..."
            oninput="renderReading()"></textarea>
  <div class="row">
    <button class="secondary" onclick="useTranslation()">⬇ Use my translation</button>
    <label for="readLang">Voice</label>
    <select id="readLang" onchange="stopReading()"></select>
  </div>
  <div class="warn" id="warnRead"></div>
  <div class="row">
    <label for="textSize">Text size</label>
    <input type="range" id="textSize" min="18" max="48" step="2" value="28" oninput="styleReader()">
    <label for="readSpeed">Speed <span id="speedLabel">0.9×</span></label>
    <input type="range" id="readSpeed" min="0.5" max="1.6" step="0.1" value="0.9" oninput="changeSpeed()">
  </div>
  <div class="row">
    <label for="readTheme">Colours</label>
    <select id="readTheme" onchange="styleReader()">
      <option value="contrast">High contrast (yellow on black)</option>
      <option value="light">Black on white</option>
      <option value="cream">Soft cream</option>
    </select>
    <label><input type="checkbox" id="wideSpacing" onchange="styleReader()"> Extra spacing</label>
  </div>
  <div class="row">
    <button id="readBtn" class="big" onclick="toggleReading()">🔊 Read Aloud</button>
    <button class="secondary big" onclick="stopReading()">⏹ Stop</button>
  </div>
  <p class="status" id="readStatus" aria-live="polite">Tap Read Aloud, or tap any sentence below.</p>
  <div id="reader" class="contrast" dir="auto"></div>
</div>
</div>

<script>
const LANGUAGES = {
  hi: ["Hindi", "hi-IN"], en: ["English", "en-IN"], bn: ["Bengali", "bn-IN"],
  ta: ["Tamil", "ta-IN"], te: ["Telugu", "te-IN"], mr: ["Marathi", "mr-IN"],
  gu: ["Gujarati", "gu-IN"], kn: ["Kannada", "kn-IN"], ml: ["Malayalam", "ml-IN"],
  pa: ["Punjabi", "pa-IN"], or: ["Odia", "or-IN"],
  fr: ["French", "fr-FR"], es: ["Spanish", "es-ES"], de: ["German", "de-DE"],
  it: ["Italian", "it-IT"], pt: ["Portuguese", "pt-BR"], ru: ["Russian", "ru-RU"],
  ar: ["Arabic", "ar-SA"], ja: ["Japanese", "ja-JP"], ko: ["Korean", "ko-KR"],
  "zh-CN": ["Chinese", "zh-CN"]
};

const $ = id => document.getElementById(id);
let recognition = null;

const INDIAN = ["hi", "or", "bn", "ta", "te", "mr", "gu", "kn", "ml", "pa", "en"];
const FOREIGN = Object.keys(LANGUAGES).filter(code => !INDIAN.includes(code)).concat("en");

// group is "indian" or "foreign"; with no group, both are listed under headings
function fillSelect(select, group) {
  select.textContent = "";
  const addTo = (parent, codes) => codes.forEach(code =>
    parent.appendChild(new Option(LANGUAGES[code][0], code)));
  if (group) {
    addTo(select, group === "foreign" ? FOREIGN : INDIAN);
    return;
  }
  for (const [label, codes] of [["Indian languages and English", INDIAN],
                                ["Foreign languages", FOREIGN.filter(c => c !== "en")]]) {
    const heading = document.createElement("optgroup");
    heading.label = label;
    addTo(heading, codes);
    select.appendChild(heading);
  }
}

function changeGroup(groupId, selectId) {
  fillSelect($(selectId), $(groupId).value);
}

function setTarget(code) {
  $("targetGroup").value = INDIAN.includes(code) ? "indian" : "foreign";
  changeGroup("targetGroup", "targetLanguage");
  $("targetLanguage").value = code;
}

fillSelect($("sourceLanguage"));
fillSelect($("targetLanguage"), "indian");
$("sourceLanguage").value = "hi";
$("targetLanguage").value = "en";

// ---------- Write Indian languages in English letters ----------
// Indian scripts share the same layout in Unicode, so one table works for all.
const CONSONANTS = ("k kh g gh ng ch chh j jh ny t th d dh n t th d dh n n " +
                    "p ph b bh m y r r l l zh v sh sh s h").split(" ");   // from 0x15
const VOWELS = {0x05:"a",0x06:"aa",0x07:"i",0x08:"ee",0x09:"u",0x0A:"oo",0x0B:"ri",
  0x0D:"e",0x0E:"e",0x0F:"e",0x10:"ai",0x11:"o",0x12:"o",0x13:"o",0x14:"au"};
const MATRAS = {0x3E:"aa",0x3F:"i",0x40:"ee",0x41:"u",0x42:"oo",0x43:"ri",0x45:"e",
  0x46:"e",0x47:"e",0x48:"ai",0x49:"o",0x4A:"o",0x4B:"o",0x4C:"au",0x57:"au"};
const NUKTA = {k:"q", j:"z", ph:"f", d:"r", dh:"rh"};
const CHILLU = ["n","n","r","l","l","k"];   // Malayalam 0D7A-0D7F

function romanizeWord(word) {
  const parts = [];       // each part: consonant(s) c + vowel v
  let joining = false, double = false, base = 0;

  for (const ch of word) {
    const cp = ch.codePointAt(0);
    if (cp === 0x200C || cp === 0x200D) continue;
    base = cp - (cp % 0x80);
    const o = cp - base;
    const last = parts[parts.length - 1];
    const add = (c, v) => parts.push({c, v, inherent: false, joined: false});

    if (base === 0x0A00 && o === 0x70) add("n", "");
    else if (base === 0x0A00 && o === 0x71) double = true;
    else if (base === 0x0D00 && o >= 0x7A) add(CHILLU[o - 0x7A], "");
    else if (cp === 0x09CE) add("t", "");
    else if ((o >= 0x15 && o <= 0x39) || (base === 0x0B00 && (o === 0x5F || o === 0x71))) {
      let c = o === 0x5F ? "y" : o === 0x71 ? "w" : CONSONANTS[o - 0x15];
      if (double) { c = c[0] + c; double = false; }
      if (joining && last) {
        last.c += c; last.v = "a"; last.inherent = true; last.joined = true;
      } else {
        parts.push({c, v: "a", inherent: true, joined: false});
      }
      joining = false;
    }
    else if (o === 0x4D && last) { last.v = ""; last.inherent = false; joining = true; }
    else if (o === 0x3C && last) { last.c = NUKTA[last.c] || last.c; }
    else if (o in MATRAS && last) { last.v = MATRAS[o]; last.inherent = false; }
    else if (o in VOWELS) add("", VOWELS[o]);
    else if (o === 0x01 || o === 0x02) add("n", "");
    else if (o === 0x03) add("h", "");
    else if (o >= 0x66 && o <= 0x6F) add(String(o - 0x66), "");
  }

  // Some languages do not pronounce every hidden "a" (Hindi says "kar", not "kara")
  const dropsFinal = [0x0900, 0x0980, 0x0A00, 0x0A80].includes(base);
  const dropsMiddle = [0x0900, 0x0A00, 0x0A80].includes(base);
  const end = parts[parts.length - 1];
  if (dropsFinal && parts.length > 1 && end.inherent && !end.joined) end.v = "";
  if (dropsMiddle) {
    for (let i = parts.length - 2; i > 0; i--) {
      const p = parts[i], next = parts[i + 1];
      if (p.inherent && !p.joined && parts[i - 1].v && next.c && next.v && !next.joined) p.v = "";
    }
  }
  const tail = parts[parts.length - 1];
  if (tail.c && tail.v === "aa") tail.v = "a";

  return parts.map(p => p.c + p.v).join("");
}

function romanize(text) {
  return text.normalize("NFC")
    .replace(/[\\u0964\\u0965]/g, ".")
    .replace(/[\\u0900-\\u0D7F\\u200C\\u200D]+/g, romanizeWord);
}

function showRoman() {
  const on = $("romanToggle").checked;
  const indian = INDIAN.includes($("targetLanguage").value);
  $("romanText").style.display = on && indian ? "block" : "none";
  $("romanText").value = on ? romanize($("translatedText").value) : "";
}

// Say one of these on its own (pause before it) to hear the text
const SPEAK_COMMANDS = ["speak it", "read it", "speak now", "स्पीक इट", "रीड इट",
  "बोल कर सुनाओ", "बोलकर सुनाओ", "पढ़ कर सुनाओ", "पढ़कर सुनाओ", "इसे बोलो"];
let translatedFrom = "";   // the text that the current translation was made from

const clean = s => s.normalize("NFC").toLowerCase()
  .replace(/[.,!?\u0964]/g, "").replace(/\\s+/g, " ").trim();
const isSpeakCommand = phrase => SPEAK_COMMANDS.some(c => clean(c) === clean(phrase));

function updateCount() {
  $("count").innerText = $("speechText").value.length + " characters";
}

function setListening(on) {
  $("startBtn").disabled = on;
  $("stopBtn").disabled = !on;
  $("startBtn").classList.toggle("listening", on);
}

function startListening() {
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SpeechRecognition) {
    $("status").innerText = "Speech recognition is not supported here. Please use Chrome.";
    return;
  }

  recognition = new SpeechRecognition();
  recognition.lang = LANGUAGES[$("sourceLanguage").value][1];
  recognition.continuous = true;
  recognition.interimResults = true;

  // Keep what is already in the box and add new speech after it
  const existing = $("speechText").value.trim();
  let failed = false;

  recognition.onstart = () => {
    $("status").innerText = "🔴 Listening... press Stop when done";
  };

  let commandHeard = false;

  recognition.onresult = event => {
    if (commandHeard) return;
    const words = [];
    for (const result of event.results) {
      const phrase = result[0].transcript.trim();
      if (result.isFinal && isSpeakCommand(phrase)) {
        commandHeard = true;     // the command itself is not added to the text
        break;
      }
      words.push(phrase);
    }
    $("speechText").value = (existing + " " + words.join(" ")).trim();
    updateCount();

    if (commandHeard) {
      recognition.abort();       // turn the mic off so it does not hear itself
      speakWritten();
    }
  };

  recognition.onerror = event => {
    if (event.error === "aborted") return;
    failed = true;
    const messages = {
      "not-allowed": "Microphone permission was denied. Allow it in the browser settings.",
      "no-speech": "No speech heard. Please try again.",
      "audio-capture": "No microphone found.",
      "language-not-supported": "This browser cannot recognise this language. Please type instead.",
      "network": "Network problem. Check your internet connection."
    };
    $("status").innerText = messages[event.error] || "Error: " + event.error;
  };

  recognition.onend = () => {
    setListening(false);
    if (!failed) $("status").innerText = "Listening stopped";
  };

  setListening(true);
  recognition.start();
}

function stopListening() {
  if (recognition) recognition.stop();
}

// The free MyMemory API accepts at most 500 bytes per request,
// so longer text is split into smaller pieces.
function splitText(text, maxBytes = 450) {
  const size = s => new TextEncoder().encode(s).length;
  const chunks = [];
  let current = "";
  const words = text.split(/\\s+/).flatMap(w =>
    size(w) > maxBytes ? w.match(/.{1,100}/gu) : [w]);
  for (const word of words) {
    const next = current ? current + " " + word : word;
    if (size(next) > maxBytes && current) {
      chunks.push(current);
      current = word;
    } else {
      current = next;
    }
  }
  if (current) chunks.push(current);
  return chunks;
}

async function translate(text, source, target) {
  if (source === target) return text;
  const results = [];
  for (const chunk of splitText(text)) {
    const url = "https://api.mymemory.translated.net/get?q=" +
      encodeURIComponent(chunk) + "&langpair=" + source + "|" + target;
    const response = await fetch(url);
    const data = await response.json();
    if (Number(data.responseStatus) !== 200) {
      throw new Error(data.responseDetails || "Service unavailable");
    }
    results.push(data.responseData.translatedText);
  }
  return results.join(" ");
}

async function translateText() {
  $("backCheck").innerText = "";
  const text = $("speechText").value.trim();
  const source = $("sourceLanguage").value;
  const target = $("targetLanguage").value;
  const status = $("translationStatus");

  if (!text) {
    status.innerText = "Please speak or type some text first.";
    return;
  }
  if (source === target) {
    $("translatedText").value = text;
    translatedFrom = text;
    showRoman();
    status.innerText = "Same language selected, so no translation was needed.";
    return;
  }

  $("translateBtn").disabled = true;
  $("translatedText").value = "";
  showRoman();
  status.innerText = "Translating...";

  try {
    const translation = await translate(text, source, target);
    $("translatedText").value = translation;
    translatedFrom = text;
    showRoman();
    status.innerText = "✅ Translation completed!";
  } catch (error) {
    status.innerText = "Translation failed: " + error.message;
  } finally {
    $("translateBtn").disabled = false;
  }
}

// Voice command: read the translation if it is up to date, else the written text
function speakWritten() {
  const current = $("speechText").value.trim();
  if ($("translatedText").value.trim() && current === translatedFrom) {
    speakTranslation();
  } else {
    speak(current, $("sourceLanguage").value);
  }
}

function speakTranslation() {
  speak($("translatedText").value.trim(), $("targetLanguage").value);
}

function findVoice(code) {
  const wanted = LANGUAGES[code][1];
  const voices = window.speechSynthesis.getVoices();
  return voices.find(v => v.lang.replace("_", "-") === wanted) ||
         voices.find(v => v.lang.startsWith(code));
}

// Odia and Hindi letters line up in Unicode, so a Hindi voice can sound out Odia
function odiaToHindiLetters(text) {
  return text.normalize("NFC")
    .replace(/\\u0B5F/g, "\\u092F").replace(/\\u0B71/g, "\\u0935")
    .replace(/[\\u0B01-\\u0B6F]/g, ch => String.fromCharCode(ch.charCodeAt(0) - 0x200));
}

// Returns a ready utterance, or null when this device has no suitable voice
function makeSpeech(text, code) {
  let voice = findVoice(code);
  let lang = LANGUAGES[code][1];
  if (!voice && code === "or" && findVoice("hi")) {
    voice = findVoice("hi");
    lang = "hi-IN";
    text = odiaToHindiLetters(text);
  }
  if (!voice && window.speechSynthesis.getVoices().length) return null;
  const speech = new SpeechSynthesisUtterance(text);
  speech.lang = lang;
  if (voice) speech.voice = voice;
  return speech;
}

function speak(text, code, status = $("translationStatus")) {
  if (!text) {
    status.innerText = "There is no text to speak yet.";
    return;
  }

  window.speechSynthesis.cancel();
  const speech = makeSpeech(text, code);
  if (!speech) {
    status.innerText = "No " + LANGUAGES[code][0] + " voice is installed on this device.";
    return;
  }
  speech.rate = 0.9;

  speech.onstart = () => status.innerText = "🔊 Speaking...";
  speech.onend = () => status.innerText = "Finished speaking.";
  speech.onerror = () => status.innerText = "Speech playback stopped or failed.";
  window.speechSynthesis.speak(speech);
}

function stopSpeaking() {
  window.speechSynthesis.cancel();
  $("translationStatus").innerText = "Speech stopped.";
}

function copyTranslation() {
  const box = $("romanToggle").checked ? $("romanText") : $("translatedText");
  if (!box.value) return;
  box.select();
  const ok = document.execCommand("copy");
  $("translationStatus").innerText = ok ? "Copied!" : "Press Ctrl+C to copy.";
}

function swapLanguages() {
  const source = $("sourceLanguage");
  const target = $("targetLanguage");
  const oldSource = source.value;
  source.value = target.value;
  setTarget(oldSource);
  $("backCheck").innerText = "";
  updateWarnings();
  if ($("translatedText").value) {
    $("speechText").value = $("translatedText").value;
    $("translatedText").value = "";
    updateCount();
  }
  showRoman();
}

function clearAll() {
  if (recognition) recognition.abort();
  window.speechSynthesis.cancel();
  $("speechText").value = "";
  $("translatedText").value = "";
  $("translationStatus").innerText = "";
  showRoman();
  updateCount();
}

// ---------- Live conversation ----------
fillSelect($("langA"));
fillSelect($("langB"));
$("langA").value = "hi";
$("langB").value = "en";

let turn = 0;              // changes on every new turn or stop, so old results are ignored
let talkRecognition = null;

function talkBusy(on) {
  $("talkA").disabled = on;
  $("talkB").disabled = on;
}

function stopTalk() {
  turn++;
  if (talkRecognition) talkRecognition.abort();
  window.speechSynthesis.cancel();
  talkBusy(false);
  $("talkA").classList.remove("listening");
  $("talkB").classList.remove("listening");
  $("talkStatus").innerText = "Stopped. Press A or B to speak.";
}

function clearTalk() {
  stopTalk();
  $("log").textContent = "";
}

function takeTurn(person) {
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  const status = $("talkStatus");
  if (!SpeechRecognition) {
    status.innerText = "Speech recognition is not supported here. Please use Chrome.";
    return;
  }

  stopTalk();
  const myTurn = turn;
  const source = $(person === "A" ? "langA" : "langB").value;
  const target = $(person === "A" ? "langB" : "langA").value;
  const button = $("talk" + person);
  let heard = "";
  let problem = "";

  talkRecognition = new SpeechRecognition();
  talkRecognition.lang = LANGUAGES[source][1];

  talkRecognition.onresult = event => {
    heard = Array.from(event.results).map(r => r[0].transcript).join(" ").trim();
  };
  talkRecognition.onerror = event => { problem = event.error; };

  // The turn ends by itself when the person stops speaking
  talkRecognition.onend = async () => {
    if (myTurn !== turn) return;
    button.classList.remove("listening");
    if (!heard) {
      talkBusy(false);
      status.innerText = problem === "not-allowed"
        ? "Microphone permission was denied."
        : problem === "language-not-supported"
        ? "This browser cannot recognise " + LANGUAGES[source][0] + " speech."
        : "Nothing was heard. Please try again.";
      return;
    }
    status.innerText = "Translating...";
    try {
      const result = await translate(heard, source, target);
      if (myTurn !== turn) return;
      addBubble(person, heard, result, target);
      status.innerText = "Done. The other person can reply.";
      speak(result, target, status);
    } catch (error) {
      if (myTurn !== turn) return;
      status.innerText = "Translation failed: " + error.message;
    }
    talkBusy(false);
  };

  talkBusy(true);
  button.classList.add("listening");
  status.innerText = "🔴 Listening to Person " + person + "...";
  talkRecognition.start();
}

function addBubble(person, original, result, target) {
  const bubble = document.createElement("div");
  bubble.className = "bubble " + person.toLowerCase();
  const add = (tag, text, cls) => {
    const el = document.createElement(tag);
    el.textContent = text;
    if (cls) el.className = cls;
    bubble.appendChild(el);
    return el;
  };
  add("small", "Person " + person + " said: " + original);
  add("div", result, "result");
  const roman = romanize(result);
  if ($("talkRoman").checked && roman !== result) add("div", roman);
  add("button", "🔊 Replay", "secondary").onclick =
    () => speak(result, target, $("talkStatus"));
  $("log").appendChild(bubble);
  $("log").scrollTop = $("log").scrollHeight;
}

// ---------- Accessibility reading mode ----------
$("readLang").add(new Option("Auto detect", "auto"));
for (const [code, [name]] of Object.entries(LANGUAGES)) $("readLang").add(new Option(name, code));

let sentences = [];
let position = 0;       // sentence to read next
let reading = false;
let readRun = 0;        // changes on every start or stop, so old events are ignored

function detectLanguage(text) {
  const scripts = { hi: /[\u0900-\u097F]/, bn: /[\u0980-\u09FF]/, pa: /[\u0A00-\u0A7F]/,
    gu: /[\u0A80-\u0AFF]/, or: /[\u0B00-\u0B7F]/, ta: /[\u0B80-\u0BFF]/,
    te: /[\u0C00-\u0C7F]/, kn: /[\u0C80-\u0CFF]/, ml: /[\u0D00-\u0D7F]/ };
  Object.assign(scripts, { ja: /[\\u3040-\\u30FF]/, ko: /[\\uAC00-\\uD7AF]/,
    "zh-CN": /[\\u4E00-\\u9FFF]/, ar: /[\\u0600-\\u06FF]/, ru: /[\\u0400-\\u04FF]/ });
  const found = Object.keys(scripts).find(code => scripts[code].test(text));
  return found || "en";
}

function renderReading() {
  stopReading();
  const reader = $("reader");
  reader.textContent = "";
  // split after . ! ? or the Hindi full stop, and at new lines
  sentences = $("readInput").value.match(/[^.!?।。！？؟\\n]*[.!?।。！？؟\\n]+|[^.!?।。！？؟\\n]+$/g) || [];
  sentences.forEach((sentence, i) => {
    const span = document.createElement("span");
    span.textContent = sentence;
    span.tabIndex = 0;
    span.onclick = () => readFrom(i);
    span.onkeydown = e => { if (e.key === "Enter") readFrom(i); };
    reader.appendChild(span);
  });
}

function highlight(index) {
  Array.from($("reader").children).forEach((span, i) =>
    span.classList.toggle("current", i === index));
  const current = $("reader").children[index];
  if (current) current.scrollIntoView({ block: "nearest" });
}

function readFrom(index) {
  if (!sentences.length) {
    $("readStatus").innerText = "Please type or paste some text first.";
    return;
  }
  window.speechSynthesis.cancel();
  const run = ++readRun;
  reading = true;
  position = index;
  $("readBtn").innerText = "⏸ Pause";
  $("readStatus").innerText = "🔊 Reading...";

  const next = () => {
    if (run !== readRun) return;
    if (position >= sentences.length) {
      stopReading();
      $("readStatus").innerText = "Finished reading.";
      return;
    }
    highlight(position);
    const text = sentences[position].trim();
    if (!text) { position++; next(); return; }

    let code = $("readLang").value;
    if (code === "auto") code = detectLanguage(text);
    const speech = makeSpeech(text, code);
    if (!speech) {
      stopReading();
      $("readStatus").innerText = "No " + LANGUAGES[code][0] + " voice is installed on this device.";
      return;
    }
    speech.rate = Number($("readSpeed").value);
    speech.onend = () => { if (run === readRun) { position++; next(); } };
    speech.onerror = () => {
      if (run !== readRun) return;
      stopReading();
      $("readStatus").innerText = "Reading could not continue.";
    };
    window.speechSynthesis.speak(speech);
  };
  next();
}

function toggleReading() {
  if (!reading) { readFrom(position < sentences.length ? position : 0); return; }
  // pause: remember the sentence and start it again on resume
  readRun++;
  reading = false;
  window.speechSynthesis.cancel();
  $("readBtn").innerText = "▶ Resume";
  $("readStatus").innerText = "Paused.";
}

function stopReading() {
  readRun++;
  reading = false;
  position = 0;
  window.speechSynthesis.cancel();
  highlight(-1);
  $("readBtn").innerText = "🔊 Read Aloud";
  $("readStatus").innerText = "Tap Read Aloud, or tap any sentence below.";
}

function changeSpeed() {
  $("speedLabel").innerText = $("readSpeed").value + "×";
  if (reading) readFrom(position);     // apply the new speed straight away
}

function styleReader() {
  const reader = $("reader");
  reader.className = $("readTheme").value;
  reader.style.fontSize = $("textSize").value + "px";
  const wide = $("wideSpacing").checked;
  reader.style.lineHeight = wide ? "2.2" : "1.6";
  reader.style.letterSpacing = wide ? "0.05em" : "normal";
  reader.style.wordSpacing = wide ? "0.2em" : "normal";
}
styleReader();

function useTranslation() {
  const text = $("translatedText").value.trim();
  if (!text) {
    $("readStatus").innerText = "Translate something in the Translator tab first.";
    return;
  }
  $("readInput").value = text;
  renderReading();
  $("readLang").value = $("targetLanguage").value;
}

// ---------- Simplify difficult English ----------
// "hard word or phrase=easy one". Add your own to this list.
const EASY = `in order to=to;due to the fact that=because;in the event that=if;prior to=before;
subsequent to=after;with regard to=about;in addition to=besides;a large number of=many;
a majority of=most;at this point in time=now;in spite of=despite;for the purpose of=for;
utilize=use;utilizes=uses;utilized=used;utilizing=using;commence=start;commences=starts;
commenced=started;terminate=end;terminates=ends;terminated=ended;endeavour=try;endeavor=try;
ascertain=find out;facilitate=help;facilitates=helps;facilitated=helped;demonstrate=show;
demonstrates=shows;demonstrated=showed;indicate=show;indicates=shows;indicated=showed;
obtain=get;obtains=gets;obtained=got;purchase=buy;purchased=bought;is required to=must;are required to=must;require=need;
requires=needs;required=needed;assist=help;assists=helps;assisted=helped;assistance=help;
sufficient=enough;insufficient=not enough;numerous=many;approximately=about;additional=extra;
furthermore=also;moreover=also;however=but;nevertheless=still;consequently=so;therefore=so;
thus=so;hence=so;subsequently=later;previously=before;currently=now;frequently=often;
occasionally=sometimes;immediately=at once;initial=first;initially=at first;final=last;
ultimately=in the end;objective=goal;objectives=goals;component=part;components=parts;
methodology=method;comprehend=understand;comprehends=understands;elucidate=explain;
elucidates=explains;enumerate=list;implement=carry out;implemented=carried out;
implementation=carrying out;mitigate=reduce;mitigates=reduces;alleviate=ease;enhance=improve;
enhances=improves;enhanced=improved;augment=increase;diminish=reduce;diminishes=reduces;
accelerate=speed up;accumulate=collect;accumulates=collects;allocate=give;allocated=given;
anticipate=expect;anticipated=expected;attain=reach;beneficial=helpful;detrimental=harmful;
complex=hard;complicated=hard;crucial=very important;essential=necessary;significant=important;
significantly=greatly;substantial=large;substantially=greatly;predominantly=mainly;
primarily=mainly;principal=main;fundamental=basic;inevitable=certain to happen;
prohibit=ban;prohibits=bans;prohibited=banned;permit=allow;permits=allows;permitted=allowed;
mandatory=required;optimal=best;prevalent=common;scrutinize=examine;disseminate=spread;
procure=get;reside=live;resides=lives;remuneration=pay;erroneous=wrong;ambiguous=unclear;
meticulous=careful;meticulously=carefully;paramount=most important;plethora=lot;
proficient=skilled;rectify=fix;reiterate=repeat;stringent=strict;unprecedented=never seen before;
exacerbate=worsen;exacerbates=worsens;pertaining to=about;notwithstanding=despite;
aforementioned=earlier;henceforth=from now on;whereas=while;endeavours=efforts`;

const EASY_WORDS = new Map(EASY.split(";").map(pair => pair.trim().split("=")));
// longer phrases are matched first
const HARD_PATTERN = new RegExp("\\\\b(?:(an?)\\\\s+)?(" +
  [...EASY_WORDS.keys()].sort((a, b) => b.length - a.length).join("|") + ")\\\\b", "gi");

const capital = text => text.charAt(0).toUpperCase() + text.slice(1);

function simplify(text) {
  const changes = new Set();
  let result = text.replace(HARD_PATTERN, (match, article, word) => {
    let easy = EASY_WORDS.get(word.toLowerCase());
    changes.add(word.toLowerCase() + " → " + easy);
    if (word[0] === word[0].toUpperCase()) easy = capital(easy);
    if (!article) return easy;
    // keep "a" or "an" correct for the new word
    let fixed = /^[aeiou]/i.test(easy) ? "an" : "a";
    if (article[0] === "A") fixed = capital(fixed);
    return fixed + " " + easy;
  });
  // break long sentences into shorter ones
  result = result
    .replace(/;\\s*(\\w)/g, (m, c) => ". " + c.toUpperCase())
    .replace(/,\\s+(but|so|also|still)\\b,?\\s*/gi, (m, w) => ". " + capital(w.toLowerCase()) + " ");
  result = result.replace(/\\b(But|So|Also|Still), /g, "$1 ");
  return { result, changes: [...changes] };
}

fillSelect($("simpleTarget"), "indian");
let simpleRun = 0;
let simpleCode = "en";

const COMMON = new Set(("the a an and or but if so of to in on at by for from with as is are was " +
  "were be been being it its this that these those he she they them his her their we our you your i " +
  "not no can will would could should may might must have has had do does did than then there which " +
  "who what when where how also more most some any all each other into about over such only very").split(" "));

const englishSentences = text =>
  text.replace(/\\s+/g, " ").split(/(?<=[.!?])\\s+(?=[A-Z"'(0-9])/).filter(Boolean);
const wordsIn = text => (text.toLowerCase().match(/[a-z][a-z'-]*/g) || []);

// Keeps the most important sentences, word for word and in their original order
function summarize(text, count) {
  const all = englishSentences(text);
  const often = {};
  wordsIn(text).filter(w => !COMMON.has(w)).forEach(w => often[w] = (often[w] || 0) + 1);
  const score = (sentence, i) => {
    const words = wordsIn(sentence).filter(w => !COMMON.has(w));
    const total = words.reduce((sum, w) => sum + often[w], 0);
    return total / Math.sqrt(words.length || 1) * (i === 0 ? 1.3 : 1);
  };
  const best = all.map((sentence, i) => ({ sentence, i, score: score(sentence, i) }))
    .sort((x, y) => y.score - x.score).slice(0, count).sort((x, y) => x.i - y.i);
  return { result: best.map(x => x.sentence).join(" "), kept: best.length, total: all.length };
}

async function meaningOf(word) {
  if (EASY_WORDS.has(word)) return EASY_WORDS.get(word);
  try {
    const response = await fetch("https://api.dictionaryapi.dev/api/v2/entries/en/" +
                                 encodeURIComponent(word));
    const data = await response.json();
    return data[0].meanings[0].definitions[0].definition;
  } catch (error) {
    return "";
  }
}

async function explainWords() {
  const status = $("simpleStatus");
  const list = $("wordList");
  const hard = [...new Set(wordsIn($("hardText").value))]
    .filter(w => EASY_WORDS.has(w) || (w.length >= 9 && !COMMON.has(w)))
    .slice(0, 8);
  list.textContent = "";
  if (!hard.length) {
    status.innerText = "No difficult words found. Paste some English text first.";
    return;
  }
  status.innerText = "Looking up words...";
  const target = $("simpleTarget").value;
  for (const word of hard) {
    const meaning = await meaningOf(word);
    let line = meaning || "No meaning found. Check your internet or a dictionary.";
    if (target !== "en" && meaning) {
      try { line += "  |  " + await translate(meaning, "en", target); }
      catch (error) { line += "  |  (translation unavailable)"; }
    }
    const card = document.createElement("div");
    card.className = "word";
    const name = document.createElement("b");
    name.textContent = word + ": ";
    card.appendChild(name);
    card.appendChild(document.createTextNode(line));
    list.appendChild(card);
  }
  status.innerText = "✅ Done!";
}

async function simplifyText(mode) {
  const text = $("hardText").value.trim();
  const status = $("simpleStatus");
  if (!text) {
    status.innerText = "Please paste some English text first.";
    return;
  }
  const run = ++simpleRun;
  const target = $("simpleTarget").value;
  let result;
  if (mode === "summary") {
    const summary = summarize(text, Number($("summaryLength").value));
    result = summary.result;
    $("resultLabel").innerText = "Summary";
    $("changedWords").innerText = "Kept " + summary.kept + " of " + summary.total +
      " sentences, in the original words. Read the full text for important details.";
  } else {
    const simple = simplify(text);
    result = simple.result;
    $("resultLabel").innerText = "Simple English";
    $("changedWords").innerText = simple.changes.length
      ? "Words made easier: " + simple.changes.join(", ")
      : "No words from the built-in list were found.";
  }
  $("simpleEnglish").value = result;
  $("simpleOtherBox").style.display = "none";
  $("simpleOther").value = "";
  simpleCode = "en";
  status.innerText = "✅ Done!";
  if (target === "en") return;

  status.innerText = "Translating...";
  $("simplifyBtn").disabled = $("summaryBtn").disabled = true;
  try {
    const translated = await translate(result, "en", target);
    if (run !== simpleRun) return;
    simpleCode = target;
    $("simpleOtherLabel").innerText = LANGUAGES[target][0];
    $("simpleOther").value = translated;
    const roman = romanize(translated);
    $("simpleRoman").innerText = roman === translated ? "" : "In English letters: " + roman;
    $("simpleOtherBox").style.display = "block";
    status.innerText = "✅ Done!";
  } catch (error) {
    status.innerText = "Translation failed: " + error.message;
  } finally {
    $("simplifyBtn").disabled = $("summaryBtn").disabled = false;
  }
}

const simpleOutput = () =>
  (simpleCode === "en" ? $("simpleEnglish") : $("simpleOther")).value.trim();

function listenSimple() {
  speak(simpleOutput(), simpleCode, $("simpleStatus"));
}

function readSimple() {
  const text = simpleOutput();
  if (!text) {
    $("simpleStatus").innerText = "Simplify some text first.";
    return;
  }
  $("readInput").value = text;
  showTab("read");
  renderReading();
  $("readLang").value = simpleCode;
}

// ---------- Translation check ----------
async function checkTranslation() {
  const box = $("backCheck");
  const text = $("translatedText").value.trim();
  const source = $("sourceLanguage").value;
  const target = $("targetLanguage").value;
  if (!text || source === target) {
    box.innerText = "Translate between two different languages first.";
    return;
  }
  box.innerText = "Checking...";
  try {
    const back = await translate(text, target, source);
    box.innerText = "Translated back: " + back +
      "\\nIf the meaning differs from your sentence, try shorter, simpler wording.";
  } catch (error) {
    box.innerText = "Check failed: " + error.message;
  }
}

// ---------- Warnings for missing language support ----------
const MIC_UNSURE = ["or"];   // browser speech recognition support is not confirmed

function voiceWarning(code) {
  if (!("speechSynthesis" in window)) return "This browser cannot read text aloud.";
  const voices = window.speechSynthesis.getVoices();
  if (!voices.length || findVoice(code)) return "";
  if (code === "or" && findVoice("hi")) {
    return "No Odia voice here: a Hindi voice will be used, so pronunciation is approximate.";
  }
  return "No " + LANGUAGES[code][0] + " voice on this device, so it cannot be read aloud.";
}

function micWarning(code) {
  if (!(window.SpeechRecognition || window.webkitSpeechRecognition)) {
    return "This browser has no speech recognition. Please type, or use Chrome.";
  }
  return MIC_UNSURE.includes(code)
    ? LANGUAGES[code][0] + " speech may not be recognised. If it fails, please type instead." : "";
}

function updateWarnings() {
  const show = (id, list) => $(id).innerText = [...new Set(list.filter(Boolean))].join("\\n");
  const value = id => $(id).value;
  show("warnSource", [micWarning(value("sourceLanguage"))]);
  show("warnTarget", [voiceWarning(value("targetLanguage"))]);
  show("warnTalk", ["langA", "langB"].flatMap(id =>
    [micWarning(value(id)), voiceWarning(value(id))]));
  show("warnSimple", [voiceWarning(value("simpleTarget"))]);
  show("warnRead", [value("readLang") === "auto" ? "" : voiceWarning(value("readLang"))]);
}

document.addEventListener("change", updateWarnings);
window.speechSynthesis.onvoiceschanged = updateWarnings;
updateWarnings();

// Switching tabs stops the microphone and the voice
function showTab(name) {
  if (recognition) recognition.abort();
  stopTalk();
  stopReading();
  for (const [tab, panel, button] of [["translate", "translatePanel", "tabTranslate"],
       ["talk", "talkPanel", "tabTalk"], ["read", "readPanel", "tabRead"],
       ["simple", "simplePanel", "tabSimple"]]) {
    $(panel).style.display = tab === name ? "block" : "none";
    $(button).classList.toggle("active", tab === name);
  }
}

// Load the voice list early so it is ready when Listen is pressed
window.speechSynthesis.getVoices();
</script>
</body>
</html>
"""

# st.iframe replaces the deprecated components.html in newer Streamlit versions
if hasattr(st, "iframe"):
    st.iframe(APP_HTML, height=1140)
else:
    import streamlit.components.v1 as components
    components.html(APP_HTML, height=1140, scrolling=True)

st.caption("Best experienced in Google Chrome. Translation by MyMemory.")