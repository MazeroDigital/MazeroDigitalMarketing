/* Mazero UGC Content Agent — Frontend */

document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("ugc-form");
  const generateBtn = document.getElementById("generate-btn");
  const btnText = generateBtn.querySelector(".btn-text");
  const btnLoading = generateBtn.querySelector(".btn-loading");
  const resultsContainer = document.getElementById("results-container");
  const resultsContent = document.getElementById("results-content");
  const resultsMeta = document.getElementById("results-meta");
  const usageTips = document.getElementById("usage-tips");

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    await generateContent();
  });

  async function generateContent() {
    // Show loading state
    btnText.style.display = "none";
    btnLoading.style.display = "inline";
    generateBtn.disabled = true;
    resultsContainer.style.display = "none";

    // Clear previous error
    const existingError = document.querySelector(".error-message");
    if (existingError) existingError.remove();

    const payload = {
      content_type: form.content_type.value,
      platform: form.platform.value,
      tone: form.tone.value,
      brand_name: form.brand_name.value.trim(),
      product_or_service: form.product_or_service.value.trim(),
      target_audience: form.target_audience.value.trim() || "general audience",
      key_message: form.key_message.value.trim(),
      additional_context: form.additional_context.value.trim(),
      num_variations: parseInt(form.num_variations.value),
    };

    try {
      const response = await fetch("/api/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });

      if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || "Generation failed");
      }

      const data = await response.json();
      renderResults(data);
    } catch (err) {
      showError(err.message);
    } finally {
      btnText.style.display = "inline";
      btnLoading.style.display = "none";
      generateBtn.disabled = false;
    }
  }

  function renderResults(data) {
    // Meta tags
    resultsMeta.innerHTML = `
      <span class="meta-tag">${formatLabel(data.content_type)}</span>
      <span class="meta-tag">${formatLabel(data.platform)}</span>
      <span class="meta-tag">${formatLabel(data.tone)}</span>
    `;

    // Content cards
    resultsContent.innerHTML = data.pieces
      .map(
        (piece) => `
      <div class="content-card">
        <div class="card-header">
          <span class="variation-label">Variation ${piece.variation}</span>
          <button class="copy-btn" onclick="copyContent(this, ${JSON.stringify(piece.content).replace(/"/g, "&quot;")})">
            Copy
          </button>
        </div>
        <div class="card-content">${escapeHtml(piece.content)}</div>
        ${
          piece.hook || piece.hashtags || piece.cta
            ? `<div class="card-details">
            ${piece.hook ? `<div class="detail-row"><span class="detail-label">Hook</span><span class="detail-value">${escapeHtml(piece.hook)}</span></div>` : ""}
            ${piece.cta ? `<div class="detail-row"><span class="detail-label">CTA</span><span class="detail-value">${escapeHtml(piece.cta)}</span></div>` : ""}
            ${piece.hashtags ? `<div class="detail-row"><span class="detail-label">Hashtags</span><span class="detail-value">${escapeHtml(piece.hashtags)}</span></div>` : ""}
          </div>`
            : ""
        }
      </div>
    `
      )
      .join("");

    // Usage tips
    if (data.usage_tips) {
      usageTips.innerHTML = `
        <h3>Usage Tips</h3>
        <p>${escapeHtml(data.usage_tips)}</p>
      `;
      usageTips.style.display = "block";
    } else {
      usageTips.style.display = "none";
    }

    resultsContainer.style.display = "block";
    resultsContainer.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  function showError(message) {
    const errorDiv = document.createElement("div");
    errorDiv.className = "error-message";
    errorDiv.textContent = message;
    form.parentNode.appendChild(errorDiv);
  }

  function formatLabel(value) {
    return value.replace(/_/g, " ").replace(/\b\w/g, (c) => c.toUpperCase());
  }

  function escapeHtml(text) {
    const div = document.createElement("div");
    div.textContent = text;
    return div.innerHTML;
  }
});

function copyContent(btn, text) {
  navigator.clipboard.writeText(text).then(() => {
    btn.textContent = "Copied!";
    btn.classList.add("copied");
    setTimeout(() => {
      btn.textContent = "Copy";
      btn.classList.remove("copied");
    }, 2000);
  });
}
