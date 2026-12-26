# Interactive Math Explorers

Four standalone HTML/CSS/JavaScript math handouts (no build step, no frameworks, touch-friendly, plain teacher-handout style).

## Files Included

- `index.html` — Simple landing page linking to all four explorers
- `parabola-explorer.html` — Algebra 1: Parabola explorer with vertex & standard form toggle
- `function-transformations.html` — Algebra 1/2: Parent functions (`x²`, `|x|`, `√x`, `1/x`, `2ˣ`) with `a`, `h`, `k` sliders
- `riemann-sums.html` — Calculus: Left, right, midpoint, and trapezoid sums (`n = 1–100`)
- `normal-distribution.html` — Statistics: Bell curve with `μ`, `σ` sliders and draggable bounds
- `README.md` — These instructions

## Upload to GitHub & Host with GitHub Pages

### Option A: Browser upload (easiest)
1. Unzip `math-explorers.zip`.
2. Go to https://github.com and create a **New repository** (e.g. `math-explorers`, set to **Public**).
3. Click **uploading an existing file**.
4. Drag all files from inside the `math-explorers` folder into the browser and click **Commit changes**.

### Option B: Git CLI
```bash
cd math-explorers
git init
git add .
git commit -m "Add 4 interactive math explorers"
git branch -M main
git remote add origin https://github.com/<YOUR-USERNAME>/math-explorers.git
git push -u origin main
```

### Turn on GitHub Pages
1. In your repo, open **Settings → Pages**.
2. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
3. Choose branch **`main`** and folder **`/ (root)`**, then click **Save**.
4. After ~1 minute, your site will be live at:
   `https://<YOUR-USERNAME>.github.io/math-explorers/`
