// Frame grabber with a single verify() call. The endpoint below is a placeholder
// for your server route that wraps the FaceOnLive SDK.
const ENDPOINT = "/api/verify";

const el = {
  video: document.getElementById("camera"),
  canvas: document.getElementById("snapshot"),
  button: document.getElementById("capture"),
  status: document.getElementById("status"),
  result: document.getElementById("result"),
};

const setStatus = (text) => { el.status.textContent = text; };

function grabFrame() {
  el.canvas.width = el.video.videoWidth;
  el.canvas.height = el.video.videoHeight;
  el.canvas.getContext("2d").drawImage(el.video, 0, 0);
  return new Promise((resolve) => el.canvas.toBlob(resolve, "image/jpeg", 0.92));
}

async function verify() {
  el.button.disabled = true;
  el.result.hidden = true;
  setStatus("Scanning...");
  try {
    const blob = await grabFrame();
    const body = new FormData();
    body.append("image", blob, "frame.jpg");
    const res = await fetch(ENDPOINT, { method: "POST", body });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const json = await res.json();
    setStatus(json.passed ? "Identity confirmed." : "Could not confirm identity.");
    el.result.textContent = JSON.stringify(json, null, 2);
    el.result.hidden = false;
  } catch (err) {
    setStatus("Something went wrong: " + err.message);
  } finally {
    el.button.disabled = false;
  }
}

el.button.addEventListener("click", verify);

navigator.mediaDevices
  .getUserMedia({ video: { facingMode: "user" } })
  .then((stream) => { el.video.srcObject = stream; })
  .catch(() => {
    setStatus("Please allow camera access to continue.");
    el.button.disabled = true;
  });
