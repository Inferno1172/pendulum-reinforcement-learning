# Part B Canva Presentation Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build and verify an editable six-slide Canva presentation that communicates the completed Part B DQN work in exactly four minutes using the notebook's original evidence.

**Architecture:** Extract selected executed notebook outputs and representative video frames into a temporary asset bundle, validate every displayed metric against notebook outputs, upload the assets to Canva, and generate the presentation from the approved slide-level outline. Inspect every generated page, revise text/media placement where necessary, and retain the final editable Canva design.

**Tech Stack:** Jupyter notebook JSON, Python 3.11, Pillow/imageio, Canva plugin presentation generation and editing tools.

## Global Constraints

- Use a 16:9 six-slide Canva presentation.
- Total speaking time is exactly 240 seconds: 20, 35, 40, 35, 50, and 60 seconds.
- Use the approved evidence-first editorial style with a warm neutral background, dark charcoal text, burnt-orange accents, and muted blue-grey comparison series.
- Use original notebook charts and project demonstration media; do not alter chart data, axes, legends, or statistical meaning.
- Keep audience-facing text minimal and make one evidence-based conclusion the title of each slide.
- Include all four required gravity conditions: default, zero, anti-gravity, and supergravity.
- Distinguish tuning/validation evidence from held-out evaluation.
- Do not overstate the 0.117 return difference between Double DQN and Standard DQN.
- Report held-out gravity results from 30 unseen seeds per gravity.
- Retain an editable Canva design and provide its direct Canva link.

---

### Task 1: Extract the approved notebook and video assets

**Files:**
- Create: `tmp/canva_partb/extract_assets.py`
- Create: `tmp/canva_partb/assets/architecture-dqn.png`
- Create: `tmp/canva_partb/assets/factorial-interactions.png`
- Create: `tmp/canva_partb/assets/architecture-comparison.png`
- Create: `tmp/canva_partb/assets/dqn-vs-random.png`
- Create: `tmp/canva_partb/assets/gravity-results.png`
- Create: `tmp/canva_partb/assets/demo-default.png`
- Create: `tmp/canva_partb/assets/demo-zero.png`
- Create: `tmp/canva_partb/assets/demo-anti.png`
- Create: `tmp/canva_partb/assets/demo-super.png`
- Read: `partB_DQN.ipynb`
- Read: `demonstration_videos/*.mp4`

**Interfaces:**
- Consumes: executed notebook cells and the four gravity demonstration videos.
- Produces: lossless PNG assets with a JSON manifest containing source cell numbers, image dimensions, and SHA-256 hashes.

- [ ] **Step 1: Write the asset extraction script**

The script must decode `image/png` output from notebook cells 153, 159, 204, and 207, decode the DQN architecture attachment from cell 32, and select a representative mid-episode frame from each demonstration video. It must preserve the original image pixels and record each source in `tmp/canva_partb/asset-manifest.json`.

- [ ] **Step 2: Run the extraction script**

Run: `python tmp/canva_partb/extract_assets.py`

Expected: ten PNG files and `asset-manifest.json` are created; the script prints `Extracted 10 presentation assets`.

- [ ] **Step 3: Verify asset integrity**

Run: `python -c "import json; from pathlib import Path; from PIL import Image; m=json.loads(Path('tmp/canva_partb/asset-manifest.json').read_text()); assert len(m['assets']) == 10; [Image.open(x['path']).verify() for x in m['assets']]; print('10 assets verified')"`

Expected: `10 assets verified`.

### Task 2: Validate presentation claims against executed results

**Files:**
- Create: `tmp/canva_partb/claims.json`
- Create: `tmp/canva_partb/validate_claims.py`
- Read: `partB_DQN.ipynb`

**Interfaces:**
- Consumes: executed notebook outputs for baseline, factorial tuning, architecture comparison, and held-out gravity evaluation.
- Produces: a validated claim set used verbatim in the Canva outline and speaker notes.

- [ ] **Step 1: Encode the required claims and source cells**

The claim set must include:

- Standard DQN baseline return `-189.0` versus random `-1266.1`.
- Full factorial design `27 configurations x 3 seeds = 81 runs`.
- Selected shared settings: 9 actions, learning rate `3e-4`, epsilon decay 40,000 steps.
- Double DQN mean return `-108.127776` versus Standard DQN `-108.244293`, difference `0.116517` before display rounding.
- Held-out results for default, zero, anti-gravity, and supergravity from notebook cell 200.
- Matched DQN-versus-random results from notebook cell 203.

- [ ] **Step 2: Run the validation script**

Run: `python tmp/canva_partb/validate_claims.py`

Expected: `All presentation claims match executed notebook outputs`.

### Task 3: Upload original evidence to Canva

**Files:**
- Read: `tmp/canva_partb/assets/*.png`
- Read: `demonstration_videos/*.mp4`
- Create: `tmp/canva_partb/canva-assets.txt`

**Interfaces:**
- Consumes: validated PNG assets and four local MP4 demonstrations.
- Produces: Canva asset IDs in presentation order.

- [ ] **Step 1: Upload the five primary chart/architecture assets**

Use Canva's asset upload tool with `asset_file` for the architecture, factorial-interaction, architecture-comparison, DQN-versus-random, and gravity-results images. Record returned asset IDs in `canva-assets.txt`.

- [ ] **Step 2: Upload the four gravity demonstration videos or verified stills**

Prefer the local MP4 files. If Canva rejects a video format, use the corresponding extracted PNG still without changing the slide sequence.

- [ ] **Step 3: Verify the upload set**

Use Canva asset metadata to confirm that every returned ID matches the intended file name and media type, and display every returned thumbnail as required by the Canva workflow.

### Task 4: Generate the six-slide Canva presentation

**Files:**
- Read: `docs/superpowers/specs/2026-08-02-part-b-canva-presentation-design.md`
- Read: `tmp/canva_partb/claims.json`
- Read: `tmp/canva_partb/canva-assets.txt`

**Interfaces:**
- Consumes: approved slide design, validated claims, and Canva asset IDs.
- Produces: a Canva generation job with presentation candidates.

- [ ] **Step 1: Prepare Canva presentation generation**

Call Canva presentation preparation with:

- `design_type`: `presentation`
- `length`: `6 slides, concise, timed for 4 minutes`
- `audience`: `ST1504 Deep Learning lecturer assessing a reinforcement-learning assignment`
- the approved six-slide outline and asset IDs in narrative order
- explicit evidence-first editorial visual direction in the topic brief

- [ ] **Step 2: Generate from the confirmed Canva recommendation**

After the widget confirms the visual reference and outline, start generation and wait for presentation candidates.

- [ ] **Step 3: Create the strongest candidate as an editable design**

Select the candidate that best preserves chart legibility, visual hierarchy, and media placement. Convert it into an editable Canva design and record its design ID and edit URL.

### Task 5: Inspect and revise every Canva page

**Files:**
- Create: `tmp/canva_partb/qa-ledger.txt`

**Interfaces:**
- Consumes: editable Canva design ID.
- Produces: reviewed page thumbnails and an approved or revised final design.

- [ ] **Step 1: Start a Canva editing transaction and inspect all six pages**

Retrieve the text/media inventory and one thumbnail per page. Display each thumbnail to the user as required by the Canva editing workflow.

- [ ] **Step 2: Record page-level QA**

For each page, verify:

- conclusion title is one line;
- no chart label or legend is clipped;
- chart evaluation context is present;
- all four gravity names are correct;
- displayed numbers match `claims.json`;
- body text is minimal and readable;
- slide sequence matches the 20/35/40/35/50/60-second allocation;
- media corresponds to the correct gravity.

- [ ] **Step 3: Apply required edits in draft**

Use Canva editing operations to correct text, replace incorrect media, remove excess prose, and update the title to `ST1504 CA2 - Part B: DQN Pendulum Control`.

- [ ] **Step 4: Show the revised previews and request save approval**

Do not commit the editing transaction until the user has seen the changed-page previews and explicitly approves saving.

- [ ] **Step 5: Commit the approved Canva editing transaction**

Expected: the Canva design is saved and the final direct edit link remains accessible.

### Task 6: Final accuracy and timing handoff

**Files:**
- Create: `tmp/canva_partb/final-verification.txt`

**Interfaces:**
- Consumes: final Canva design, validated claims, and six-slide timing plan.
- Produces: final verification record and user handoff.

- [ ] **Step 1: Re-fetch final design metadata and content**

Confirm six pages, the final title, and the presence of the expected slide titles and gravity labels.

- [ ] **Step 2: Verify claim and timing coverage**

Record that all displayed values match `claims.json`, all rubric areas appear, and timings sum to 240 seconds.

- [ ] **Step 3: Deliver the Canva design**

Provide the direct Canva edit link, a compact summary of the evidence used, and any remaining presenter action such as testing autoplay for embedded videos.

