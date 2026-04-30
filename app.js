const btn = document.getElementById("generateBtn");
const statusBox = document.getElementById("status");
const resultBox = document.getElementById("result");
const downloadLink = document.getElementById("downloadLink");

btn.addEventListener("click", async () => {
  const script = document.getElementById("script").value.trim();
  const language = document.getElementById("language").value;
  const ratio = document.getElementById("ratio").value;

  if (!script || script.length < 10) {
    statusBox.textContent = "Écris un script plus complet.";
    return;
  }

  btn.disabled = true;
  resultBox.classList.add("hidden");
  statusBox.innerHTML = "Génération en cours...<br>Ça peut prendre un peu de temps sur un hébergement gratuit.";

  try {
    const res = await fetch(`${API_BASE_URL}/generate`, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ script, language, ratio })
    });

    if (!res.ok) {
      const err = await res.json();
      throw new Error(err.detail || "Erreur backend");
    }

    const data = await res.json();
    const finalUrl = `${API_BASE_URL}${data.download_url}`;
    downloadLink.href = finalUrl;
    statusBox.textContent = "Vidéo générée avec succès.";
    resultBox.classList.remove("hidden");
  } catch (e) {
    statusBox.textContent = "Erreur : " + e.message;
  } finally {
    btn.disabled = false;
  }
});
