const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
recognition.lang = "en-US";
recognition.continuous = true;     // 🔥 keeps listening
recognition.interimResults = false;

let listeningActive = false;

// 🎤 Mic starts immediately when page loads
recognition.start();

document.getElementById("status").innerText = "Microphone ON";

recognition.onresult = async (event) => {
  const transcript = event.results[event.results.length - 1][0].transcript.toLowerCase();
  console.log("User:", transcript);

  // 🟢 START LISTENING
  if (transcript.includes("start listening")) {
    listeningActive = true;
    speak("I am now listening");
    return;
  }

  // 🟡 STOP LISTENING
  if (transcript.includes("stop listening")) {
    listeningActive = false;
    speak("I have stopped listening");
    return;
  }

  // 🔴 EXIT
  if (transcript.includes("exit")) {
    speak("Goodbye");
    recognition.stop();
    return;
  }

  // 💤 Ignore if not active
  if (!listeningActive) return;

  // 🔁 Send to backend
  const res = await fetch("http://127.0.0.1:5000/chat", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({ text: transcript })
  });

  const data = await res.json();
  document.getElementById("response").innerText = data.reply;
  speak(data.reply);
};

// 🎤 Manual button still works
function manualSpeak() {
  recognition.start();
}

// 🔊 TTS
function speak(text) {
  const utterance = new SpeechSynthesisUtterance(text);
  speechSynthesis.speak(utterance);
}
