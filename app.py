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
[data-testid="stCaptionContainer"] p { color: #475569; text-align: center; }
</style>
<div class="hero">
  <div class="name">🎙️ Vaani AI</div>
  <div class="tag">Voice &amp; Language Accessibility Assistant</div>
  <div class="sub">Speak, translate and listen in Indian languages and English</div>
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
#readPanel .card { border-top-color: #ea580c; }
#reader { border-radius: 14px; padding: 18px; min-height: 140px; max-height: 420px; overflow-y: auto;
          line-height: 1.6; white-space: pre-wrap; overflow-wrap: break-word; }
#reader.contrast { background: #000000; color: #ffe600; }
#reader.light { background: #ffffff; color: #000000; }
#reader.cream { background: #fbf1d9; color: #2b2620; }
#reader span { cursor: pointer; border-radius: 6px; }
#reader span:focus { outline: 3px solid #f97316; }
#reader span.current { background: #1d4ed8; color: #ffffff; }
</style>
</head>
<body>

<div class="row">
  <button class="tab active" id="tabTranslate" onclick="showTab('translate')">📝 Translator</button>
  <button class="tab" id="tabTalk" onclick="showTab('talk')">💬 Conversation</button>
  <button class="tab" id="tabRead" onclick="showTab('read')">📖 Reading</button>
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
  <textarea id="speechText" aria-label="Your text" placeholder="Speak or type here..."
            oninput="updateCount()"></textarea>
  <div class="count" id="count">0 characters</div>
  <p class="status" id="status" aria-live="polite">Ready to listen</p>
</div>

<div class="card">
  <h3>🌐 Translate</h3>
  <div class="row">
    <label for="targetLanguage">Translate into</label>
    <select id="targetLanguage"></select>
    <button id="translateBtn" onclick="translateText()">Translate</button>
  </div>
  <textarea id="translatedText" aria-label="Translation"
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
    <button class="secondary" onclick="stopTalk()">⏹ Stop</button>
    <button class="secondary" onclick="clearTalk()">🗑 Clear chat</button>
    <label><input type="checkbox" id="talkRoman" checked> Show English letters</label>
  </div>
  <p class="status" id="talkStatus" aria-live="polite">Person A or B, press your button and speak.</p>
  <div id="log"></div>
</div>
</div>

<div id="readPanel" style="display:none">
<div class="card">
  <h3>📖 Accessibility Reading Mode</h3>
  <textarea id="readInput" aria-label="Text to read" placeholder="Type or paste text here..."
            oninput="renderReading()"></textarea>
  <div class="row">
    <button class="secondary" onclick="useTranslation()">⬇ Use my translation</button>
    <label for="readLang">Voice</label>
    <select id="readLang" onchange="stopReading()"></select>
  </div>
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
  <div id="reader" class="contrast"></div>
</div>
</div>

<script>
const LANGUAGES = {
  hi: ["Hindi", "hi-IN"], en: ["English", "en-IN"], bn: ["Bengali", "bn-IN"],
  ta: ["Tamil", "ta-IN"], te: ["Telugu", "te-IN"], mr: ["Marathi", "mr-IN"],
  gu: ["Gujarati", "gu-IN"], kn: ["Kannada", "kn-IN"], ml: ["Malayalam", "ml-IN"],
  pa: ["Punjabi", "pa-IN"], or: ["Odia", "or-IN"]
};

const $ = id => document.getElementById(id);
let recognition = null;

for (const [code, [name]] of Object.entries(LANGUAGES)) {
  $("sourceLanguage").add(new Option(name, code));
  $("targetLanguage").add(new Option(name, code));
}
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
  $("romanText").style.display = on ? "block" : "none";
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
  for (const word of text.split(/\\s+/)) {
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

function speak(text, code, status = $("translationStatus")) {
  if (!text) {
    status.innerText = "There is no text to speak yet.";
    return;
  }

  window.speechSynthesis.cancel();
  const speech = new SpeechSynthesisUtterance(text);
  speech.lang = LANGUAGES[code][1];
  speech.rate = 0.9;

  const voices = window.speechSynthesis.getVoices();
  const voice = voices.find(v => v.lang.replace("_", "-") === speech.lang) ||
                voices.find(v => v.lang.startsWith(code));
  if (voice) {
    speech.voice = voice;
  } else if (voices.length) {
    status.innerText = "No " + LANGUAGES[code][0] + " voice is installed on this device.";
    return;
  }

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
  [source.value, target.value] = [target.value, source.value];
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
for (const [code, [name]] of Object.entries(LANGUAGES)) {
  $("langA").add(new Option(name, code));
  $("langB").add(new Option(name, code));
}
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
  const found = Object.keys(scripts).find(code => scripts[code].test(text));
  return found || "en";
}

function renderReading() {
  stopReading();
  const reader = $("reader");
  reader.textContent = "";
  // split after . ! ? or the Hindi full stop, and at new lines
  sentences = $("readInput").value.match(/[^.!?\u0964\\n]*[.!?\u0964\\n]+|[^.!?\u0964\\n]+$/g) || [];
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
    const speech = new SpeechSynthesisUtterance(text);
    speech.lang = LANGUAGES[code][1];
    speech.rate = Number($("readSpeed").value);
    const voices = window.speechSynthesis.getVoices();
    const voice = voices.find(v => v.lang.replace("_", "-") === speech.lang) ||
                  voices.find(v => v.lang.startsWith(code));
    if (voice) speech.voice = voice;
    else if (voices.length) {
      stopReading();
      $("readStatus").innerText = "No " + LANGUAGES[code][0] + " voice is installed on this device.";
      return;
    }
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
}

// Switching tabs stops the microphone and the voice
function showTab(name) {
  if (recognition) recognition.abort();
  stopTalk();
  stopReading();
  for (const [tab, panel, button] of [["translate", "translatePanel", "tabTranslate"],
       ["talk", "talkPanel", "tabTalk"], ["read", "readPanel", "tabRead"]]) {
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
