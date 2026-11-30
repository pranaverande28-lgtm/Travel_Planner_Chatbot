
let currentPlan = null;

const form = document.getElementById("plannerForm");
const chat = document.getElementById("chat");
const result = document.getElementById("result");

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const payload = {
    destination: document.getElementById("destination").value,
    days: document.getElementById("days").value,
    budget: document.getElementById("budget").value,
    interests: document.getElementById("interests").value
  };

  chat.innerHTML = `
    <div class="message bot">
      <div class="avatar">✈</div>
      <div class="bubble"><b>TravelMate</b><p>Creating your ${payload.days}-day ${payload.destination} plan...</p></div>
    </div>`;

  try {
    const res = await fetch("/api/plan", {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify(payload)
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "Unable to generate itinerary.");
    currentPlan = data;
    renderPlan(data);
  } catch (err) {
    chat.innerHTML += `<div class="error">${escapeHtml(err.message)}</div>`;
  }
});

function renderPlan(data){
  result.classList.remove("hidden");
  document.getElementById("tripTitle").textContent = `${data.days}-Day ${data.destination} Trip`;
  document.getElementById("tripMeta").textContent = `Budget: ₹${Number(data.budget).toLocaleString("en-IN")} • Generated ${data.generated_at}`;
  document.getElementById("totalCost").textContent = `₹${Math.round(data.estimated_total).toLocaleString("en-IN")}`;
  document.getElementById("remaining").textContent = `₹${Math.round(data.budget_remaining).toLocaleString("en-IN")}`;
  document.getElementById("tags").textContent = data.interest_tags.map(x => x[0].toUpperCase()+x.slice(1)).join(", ");

  const container = document.getElementById("daysContainer");
  container.innerHTML = data.itinerary.map(d => `
    <div class="day">
      <div class="day-head">
        <b>Day ${d.day} — ${escapeHtml(d.theme)}</b>
        <span class="cost">₹${Math.round(d.cost).toLocaleString("en-IN")}</span>
      </div>
      <div class="day-body">
        <div>🌅 <b>Morning:</b> ${escapeHtml(d.morning)}</div>
        <div>☀️ <b>Afternoon:</b> ${escapeHtml(d.afternoon)}</div>
        <div>🌆 <b>Evening:</b> ${escapeHtml(d.evening)}</div>
        <div>💡 <b>Tip:</b> ${escapeHtml(d.tips)}</div>
      </div>
    </div>
  `).join("");

  result.scrollIntoView({behavior:"smooth", block:"start"});
}

document.getElementById("downloadBtn").addEventListener("click", async () => {
  if (!currentPlan) return;
  const res = await fetch("/api/export-text", {
    method:"POST",
    headers:{"Content-Type":"application/json"},
    body:JSON.stringify(currentPlan)
  });
  const blob = await res.blob();
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = "travel_itinerary.txt";
  a.click();
  URL.revokeObjectURL(url);
});

document.getElementById("pdfBtn").addEventListener("click", () => {
  window.print();
});

function escapeHtml(value){
  return String(value).replace(/[&<>"']/g, c => ({
    "&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#039;"
  }[c]));
}
