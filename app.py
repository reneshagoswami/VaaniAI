import streamlit as st

st.set_page_config(page_title="Vaani AI", page_icon="🎙️", layout="centered")

st.title("🎙️ Vaani AI")
st.subheader("Voice & Language Accessibility Assistant")
st.write("Speak, translate and listen in Indian languages and English.")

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
.count { font-size: 12px; color: #7b8794; text-align: right; }
</style>
</head>
<body>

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
    $("translatedText").value = results.join(" ");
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

function speak(text, code) {
  const status = $("translationStatus");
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

// Load the voice list early so it is ready when Listen is pressed
window.speechSynthesis.getVoices();
</script>
</body>
</html>
"""

# st.iframe replaces the deprecated components.html in newer Streamlit versions
if hasattr(st, "iframe"):
    st.iframe(APP_HTML, height=1100)
else:
    import streamlit.components.v1 as components
    components.html(APP_HTML, height=1100, scrolling=True)

st.caption("Best experienced in Google Chrome. Translation by MyMemory.")