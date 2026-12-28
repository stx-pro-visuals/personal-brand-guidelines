# Personal Brand Guidelines — Alexis Castrejon

Version-controlled brand specification, style manifest, naming convention, and QA tooling for the `@alexis_castrejon_kit` blueprint aesthetic.

## Structure
- `manifest/style_manifest.json` — Deterministic tokens (colors, typography, spelling guardrails)
- `guidelines/SAFE_BRAND_USE.md` — Usage rules and brand constraints
- `scripts/validate_manifest.py` — Automated QA validator for manifest integrity and spelling
- `canvas/render_blueprint.html` — Single-file HTML5 `<canvas>` blueprint previewer and PNG exporter
- `assets/` — Generated and approved brand assets

## Asset Naming Convention
```text
<brand_handle>__<role>__<variant>__<base_id>--<source_id>.<ext>
```bash
mkdir -p canvas
cat << 'EOF' > canvas/render_blueprint.html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Blueprint Renderer — @alexis_castrejon_kit</title>
  <style>
    body {
      background: #101418;
      color: #e6edf3;
      font-family: "Space Mono", monospace;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 16px;
      padding: 24px;
      margin: 0;
    }
    canvas {
      border: 1px solid #30363d;
      background: #1a1f24;
      max-width: 100%;
    }
    .controls {
      display: flex;
      gap: 12px;
      flex-wrap: wrap;
      align-items: center;
    }
    input, button {
      font-family: inherit;
      padding: 8px 12px;
      background: #0d1117;
      color: #e6edf3;
      border: 1px solid #484f58;
      cursor: pointer;
    }
    button:hover { border-color: #8b949e; }
  </style>
</head>
<body>
  <div class="controls">
    <input id="title" type="text" value="ALEXIS CASTREJON" aria-label="Title" />
    <input id="subtitle" type="text" value="@alexis_castrejon_kit // BLUEPRINT SPEC" aria-label="Subtitle" />
    <button onclick="render()">Redraw</button>
    <button onclick="exportPNG()">Export PNG</button>
  </div>
  <canvas id="c" width="1200" height="630"></canvas>
  <script>
    const canvas = document.getElementById("c");
    const ctx = canvas.getContext("2d");

    function render() {
      const w = canvas.width, h = canvas.height;
      ctx.fillStyle = "#1a1f24";
      ctx.fillRect(0, 0, w, h);

      ctx.strokeStyle = "rgba(255, 255, 255, 0.06)";
      ctx.lineWidth = 1;
      for (let x = 0; x <= w; x += 40) {
        ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, h); ctx.stroke();
      }
      for (let y = 0; y <= h; y += 40) {
        ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(w, y); ctx.stroke();
      }

      ctx.strokeStyle = "#8b949e";
      ctx.lineWidth = 2;
      ctx.strokeRect(40, 40, w - 80, h - 80);

      ctx.fillStyle = "#f0f6fc";
      ctx.font = "bold 56px 'Space Mono', monospace";
      ctx.fillText(document.getElementById("title").value, 80, 290);

      ctx.fillStyle = "#8b949e";
      ctx.font = "22px 'Space Mono', monospace";
      ctx.fillText(document.getElementById("subtitle").value, 80, 340);

      ctx.fillStyle = "#6e7681";
      ctx.font = "16px 'Space Mono', monospace";
      ctx.fillText("STX-PRO-VISUALS // PERSONAL-BRAND-GUIDELINES", 80, h - 75);
    }

    function exportPNG() {
      const link = document.createElement("a");
      link.download = "alexis_castrejon_kit__blueprint__preview__v1.png";
      link.href = canvas.toDataURL("image/png");
      link.click();
    }

    render();
  </script>
</body>
</html>
