# Part B Canva Presentation Design

## Purpose

Create a six-slide Canva presentation for the four-minute Part B segment of ST1504 Assignment 2. The deck must communicate the completed reinforcement-learning work clearly, visually, and within 240 seconds. It must use the real results, charts, architecture images, demonstration videos, and reproducibility evidence already present in `partB_DQN.ipynb` and the workspace.

## Audience and success criteria

The primary audience is the ST1504 lecturer assessing the Part B presentation and demo. The presentation should make the following conclusions immediately understandable:

1. Discretised DQN is viable for the continuous-torque Pendulum task.
2. The approach and DQN modifications are technically justified.
3. Hyperparameter and architecture selection were systematic rather than based on one favourable run.
4. All four required gravity conditions were investigated.
5. Final claims are supported by held-out evaluation, saved weights, and demonstration videos.

The deck should target the 8-9 mark presentation standard by being clear, engaging, evidence-led, visually consistent, and strictly timed.

## Visual direction

Use the approved **evidence-first editorial** direction:

- 16:9 presentation format.
- Warm neutral background.
- Dark charcoal primary text.
- Burnt-orange accent for the principal result and selected configuration.
- Muted blue-grey for comparison series.
- One evidence-based conclusion as each slide title.
- Large charts and media, minimal body text.
- Short method/source footers where required.
- Small rubric-evidence labels such as `PROBLEM`, `RL RATIONALE`, `SYSTEMATIC IMPROVEMENT`, `HELD-OUT EVALUATION`, and `DEMO + REPRODUCIBILITY`.
- No decorative stock photography, dashboard-like card grids, or long paragraphs.
- No code screenshots except a compact torque mapping if the architecture visual cannot communicate it adequately.

## Slide sequence and timing

The durations below total exactly 240 seconds.

### Slide 1 - Can DQN control a continuous-action pendulum? - 20 seconds

Communication job: establish the problem, mandatory algorithm, and four required dynamics.

Visuals:

- One strong frame from a generated pendulum demonstration video.
- Compact labels for default gravity, zero gravity, anti-gravity, and supergravity.
- Minimal objective statement: apply torque to swing up and balance the pendulum.

Rubric evidence: background and explanation of the problem.

### Slide 2 - Continuous torque becomes 9 discrete actions - 35 seconds

Communication job: explain why DQN can be applied and how the implementation maps the environment to a finite action problem.

Visuals:

- The actual DQN architecture image stored in the notebook.
- State representation: `[cos(theta), sin(theta), angular velocity]`.
- A compact torque scale showing nine evenly spaced actions from -2 to +2.
- Reward represented visually as angle error, angular velocity, and torque penalties.

Essential explanation: DQN predicts one Q-value per discrete torque; replay memory, target network, and epsilon-greedy exploration stabilise learning and exploration.

Rubric evidence: application of RL with appropriate rationale.

### Slide 3 - 81 runs replaced guesswork - 40 seconds

Communication job: demonstrate systematic optimisation and repeated trials.

Visuals:

- One actual factorial or interaction chart extracted from the notebook.
- Large experimental-design equation: `27 configurations x 3 seeds = 81 runs`.
- Three selected settings: 9 actions, learning rate `3 x 10^-4`, and 40,000 epsilon-decay steps.

Method footer: candidates were ranked primarily by mean greedy evaluation return, supported by seed variability, learning-curve AUC, upright proportion, angle error, and torque use.

Rubric evidence: systematic evaluation and improvement.

### Slide 4 - Double DQN wins - narrowly - 35 seconds

Communication job: compare the four DQN variants and communicate the result without overstating it.

Visuals:

- The actual notebook architecture-comparison chart.
- Prominent values: Double DQN `-108.128`; Standard DQN `-108.244`.
- Small callout: the difference is only `0.117`, so the ranking is not decisive evidence of broad superiority.

Supporting metrics may appear only if legible: three architecture seeds, across-seed SD, and upright proportion.

Rubric evidence: architectural improvement, evaluation, and critical interpretation.

### Slide 5 - DQN beats random under every gravity - 50 seconds

Communication job: establish DQN viability and satisfy the four-gravity requirement.

Visuals:

- The actual held-out DQN-versus-random grouped chart from the notebook.
- Gravity conditions ordered as default, zero, anti-gravity, and supergravity.
- A concise conclusion that the learned policy outperformed matched random control under all four conditions.

Method footer: greedy evaluation on 30 unseen seeds per gravity using gravity-specific checkpoints.

Rubric evidence: DQN viability, required gravity investigation, and held-out evaluation.

### Slide 6 - Three conditions meet the balance criterion; supergravity remains hardest - 60 seconds

Communication job: combine the visual demo with the final quantitative conclusion and reproducibility evidence.

Visuals:

- Four representative demonstration frames or embedded videos, one per gravity condition.
- A compact table containing held-out mean return, upright proportion, and mean angle error:

| Gravity | Mean return | Upright proportion | Mean angle error |
|---|---:|---:|---:|
| Default | -164.3 | 84.9% | 0.310 |
| Zero | -63.4 | 37.1% | 0.349 |
| Anti-gravity | -62.9 | 89.3% | 0.240 |
| Supergravity | -507.7 | 56.1% | 0.699 |

Interpretation: return must be read together with physical stability metrics. Zero gravity has a relatively high return but does not meet the same upright-proportion standard; supergravity is the most difficult and variable condition.

Reproducibility strip:

- Four verified gravity-specific weight files.
- Greedy demonstrations regenerated from saved checkpoints.
- Well-documented notebook with markdown, comments, experimental protocol, results, limitations, and references.

Rubric evidence: presentation/demo, final evaluation, and Jupyter report quality.

## Source assets

Only project-owned evidence should be used for the core content:

- `partB_DQN.ipynb`
- `partB_DQN.html`
- `demonstration_videos/default_demo.mp4`
- `demonstration_videos/zero_gravity_demo.mp4`
- `demonstration_videos/anti_gravity_demo.mp4`
- `demonstration_videos/supergravity_demo.mp4`
- `saved_models/gravity_models/*.weights.h5`
- `C:\Users\moizk\Downloads\ST1504 CA2.pdf` for rubric wording and assignment requirements

Charts and architecture images must be extracted directly from the executed notebook outputs. Their plotted data, axis labels, and statistical meaning must not be altered. Cropping, scaling, background cleanup, and typography-consistent captions are allowed.

## Speaker notes

Each slide will receive concise notes matching its allocated duration. Notes must:

- explain the conclusion rather than read visible text;
- identify the experimental protocol behind each chart;
- state that higher Pendulum return is better because returns are negative penalties;
- distinguish validation results from final held-out results;
- avoid claiming that Double DQN is decisively superior to Standard DQN;
- explain why return and upright proportion can rank gravity conditions differently.

## Quality assurance

Before delivery:

1. Verify every numerical claim against the executed notebook output.
2. Confirm that all four required gravity conditions appear visibly.
3. Confirm that the slide timings total 240 seconds.
4. Review every Canva page at full size for clipping, unreadable chart labels, poor crops, or excessive text.
5. Ensure each chart includes a clear title, axes, legend, and evaluation context.
6. Ensure no notebook training chart is mislabeled as held-out evaluation.
7. Ensure demonstration media corresponds to the correct gravity-specific checkpoint.
8. Retain an editable Canva design and provide the direct design link.
