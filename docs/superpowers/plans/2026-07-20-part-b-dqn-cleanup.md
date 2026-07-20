# Part B DQN Notebook Cleanup Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Generate `partB_DQN_cleaned.ipynb` from the original notebook with consolidated narrative, corrected dependency order, cautious scientific claims, and preserved substantive experiments and outputs.

**Architecture:** A deterministic Python transformation reads the original notebook as JSON, reorders the baseline setup before first use, replaces selected markdown ranges with consolidated sections, and writes a new notebook without modifying the source. Pytest structural tests validate notebook integrity, section structure, claims, assets, outputs, and critical symbol order.

**Tech Stack:** Python 3.11, standard-library `json`, Jupyter notebook JSON format, pytest.

## Global Constraints

- Preserve `partB_DQN.ipynb` unchanged.
- Write the result as `partB_DQN_cleaned.ipynb`.
- Preserve nearly every substantive experiment and meaningful saved output.
- Do not invent repeated torque-grid experiments or improved supergravity results.
- Describe Double DQN as narrowly selected, not conclusively superior.
- Describe five actions as selected by a limited single-seed screen.
- Describe optimisation as scoped configuration optimisation.
- Describe supergravity as better than random but not satisfactorily balanced.

---

### Task 1: Define structural acceptance tests

**Files:**
- Create: `tests/test_partb_cleaned_notebook.py`
- Test: `tests/test_partb_cleaned_notebook.py`

**Interfaces:**
- Consumes: `partB_DQN.ipynb` and eventually `partB_DQN_cleaned.ipynb`.
- Produces: pytest assertions defining the cleaned-notebook contract.

- [ ] **Step 1: Add tests for source preservation and valid notebook structure**

Test that both notebooks parse as JSON, the cleaned notebook has `nbformat == 4`, contains code and markdown cells, and the source notebook hash matches the pre-transformation hash recorded by the build script.

- [ ] **Step 2: Add tests for rubric-critical content**

Assert that cleaned markdown contains the four gravity values, Standard-DQN viability language, single-seed torque-grid limitation, scoped optimisation language, inconclusive Double-DQN language, and unsuccessful supergravity-balancing language.

- [ ] **Step 3: Add tests for preserved experiments and outputs**

Assert that the cleaned notebook retains code markers for all four variants, all four gravity calls, final held-out evaluation, demonstration-video generation, and saved-weight verification. Assert no saved output has `output_type == "error"`.

- [ ] **Step 4: Add dependency-order test**

Locate the first code cell defining `BASELINE_EVALUATION_SEEDS` and `BASELINE_CONFIG`, then assert it precedes the first code cell evaluating `random_baseline_results`.

- [ ] **Step 5: Run the test and confirm the expected pre-build failure**

Run: `python -m pytest tests/test_partb_cleaned_notebook.py -q`

Expected: failure because `partB_DQN_cleaned.ipynb` does not exist.

### Task 2: Implement deterministic notebook cleanup

**Files:**
- Create: `tools/build_cleaned_notebook.py`
- Create: `partB_DQN_cleaned.ipynb` by running the script
- Test: `tests/test_partb_cleaned_notebook.py`

**Interfaces:**
- Consumes: notebook JSON from `partB_DQN.ipynb`.
- Produces: notebook JSON at `partB_DQN_cleaned.ipynb` and a source SHA-256 value in cleaned notebook metadata under `cleanup.source_sha256`.

- [ ] **Step 1: Implement notebook helpers**

Add helpers to create markdown cells, read cell source, recognise headings, replace cell ranges, and merge adjacent narrative cells while retaining attachment dictionaries.

- [ ] **Step 2: Correct baseline dependency order**

Move the baseline-configuration code cell containing `BASELINE_EPISODES`, `BASELINE_EVALUATION_SEEDS`, and `BASELINE_CONFIG` before the first `random_baseline_results` execution. Preserve the setup cell output and do not duplicate the cell.

- [ ] **Step 3: Consolidate the opening and DQN theory**

Replace repetitive introductory markdown with a compact problem table, four research questions, one workflow, a single discretisation explanation, and consolidated Standard/Double/Dueling DQN explanations. Preserve architecture-image attachments and equations.

- [ ] **Step 4: Consolidate implementation and methodology narrative**

Keep implementation code and meaningful verification outputs while merging fragmented explanations. Create one experimental-design table, one metric definition block, one seed-protocol block, and a table separating investigated choices from controlled hyperparameters.

- [ ] **Step 5: Consolidate results narrative without changing evidence**

Retain viability, torque-grid, four-variant, repeated-trial, learning-speed, gravity, held-out, trajectory, video, and weight-verification code and outputs. Replace repeated result prose with evidence-focused interpretations that use the exact saved numerical results.

- [ ] **Step 6: Consolidate discussion and conclusion**

Replace overlapping research-question answers, findings, discussion, limitations, future work, and final conclusion with a findings-strength table, compact interpretation, paired limitations/future-work table, and one final conclusion.

- [ ] **Step 7: Write the cleaned notebook**

Record source SHA-256 and cleanup metadata, preserve top-level notebook metadata, reset no outputs, and serialize UTF-8 JSON to `partB_DQN_cleaned.ipynb`.

- [ ] **Step 8: Run structural tests**

Run: `python -m pytest tests/test_partb_cleaned_notebook.py -q`

Expected: all tests pass.

### Task 3: Verify preservation, readability, and execution readiness

**Files:**
- Modify if required: `tools/build_cleaned_notebook.py`
- Modify if required: `tests/test_partb_cleaned_notebook.py`
- Verify: `partB_DQN_cleaned.ipynb`

**Interfaces:**
- Consumes: generated cleaned notebook.
- Produces: verified final notebook with reported cell and output preservation counts.

- [ ] **Step 1: Compare notebook inventories**

Report original and cleaned counts for total cells, code cells, markdown cells, code cells with outputs, image outputs, and attachments. Investigate any loss of substantive experiment code or saved results.

- [ ] **Step 2: Check referenced local artifacts**

Verify that all four `.weights.h5` files and four `.mp4` demonstration files referenced by the notebook exist under the workspace.

- [ ] **Step 3: Perform static code-order checks**

Compile every code cell with Python's `compile()` after stripping notebook-only magics, and scan for critical use-before-definition cases in the baseline path.

- [ ] **Step 4: Execute the non-expensive notebook prefix when dependencies permit**

Execute through implementation verification while excluding full training studies. If the prescribed TensorFlow 2.10.1 and Gym 0.17.3 environment is unavailable, report that constraint and rely on the user's confirmed full-run evidence plus structural verification.

- [ ] **Step 5: Run final verification**

Run: `python -m pytest tests/test_partb_cleaned_notebook.py -q`

Expected: all tests pass with no error outputs and all artifact references present.

- [ ] **Step 6: Commit implementation**

Commit the transformation script, tests, and generated cleaned notebook with a focused message after verification.
