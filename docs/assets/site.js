const lang = document.documentElement.lang;
const labels = {
  en: { done: "Mission complete", undo: "Mark incomplete", progress: "missions completed", empty: "Select a language to inspect the localized output." },
  "zh-TW": { done: "標記本關完成", undo: "改為未完成", progress: "關已完成", empty: "選擇語言以檢視本地化輸出。" },
  "zh-CN": { done: "标记本关完成", undo: "改为未完成", progress: "关已完成", empty: "选择语言查看本地化输出。" }
}[lang] || { done: "Done", undo: "Undo", progress: "complete" };
let completed = [];
try { completed = JSON.parse(localStorage.getItem("moonshot-progress") || "[]"); } catch { completed = []; }
if (!Array.isArray(completed)) completed = [];
function updateProgress() {
  const output = document.querySelector("#progress-count");
  if (output) output.textContent = `${completed.length} / 5 ${labels.progress}`;
  const button = document.querySelector("[data-complete]");
  if (button) {
    const done = completed.includes(button.dataset.complete);
    button.textContent = done ? labels.undo : labels.done;
    button.setAttribute("aria-pressed", String(done));
  }
}
function saveProgress() {
  try { localStorage.setItem("moonshot-progress", JSON.stringify(completed)); }
  catch { document.querySelector("#progress-count")?.replaceChildren(document.createTextNode("Storage unavailable / 無法保存進度")); }
  updateProgress();
}
document.querySelector("[data-complete]")?.addEventListener("click", event => {
  const id = event.currentTarget.dataset.complete;
  completed = completed.includes(id) ? completed.filter(x => x !== id) : [...completed, id];
  saveProgress();
});
document.querySelector("#reset-progress")?.addEventListener("click", () => { completed = []; saveProgress(); });
updateProgress();
document.querySelector("#film-language")?.addEventListener("change", event => {
  const selected = event.target.value;
  for (const card of document.querySelectorAll("[data-project]")) {
    const project = card.dataset.project, video = card.querySelector("video");
    video.pause();
    video.src = `../media/${project}.${selected}.mp4`;
    video.poster = `../media/${project}.${selected}.jpg`;
    video.querySelector("track").src = `../media/${project}.${selected}.vtt`;
    video.querySelector("track").srclang = selected;
    video.load();
    for (const link of card.querySelectorAll("[data-extension]"))
      link.href = `../media/${project}.${selected}.${link.dataset.extension}`;
  }
});
