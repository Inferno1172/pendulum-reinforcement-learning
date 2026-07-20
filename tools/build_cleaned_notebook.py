"""Build a streamlined Part B notebook without modifying the source notebook."""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "partB_DQN.ipynb"
OUTPUT = ROOT / "partB_DQN_cleaned.ipynb"


def markdown(text: str) -> dict:
    text = text.strip() + "\n"
    return {
        "cell_type": "markdown",
        "metadata": {},
        "source": text.splitlines(keepends=True),
    }


def main() -> None:
    source_bytes = SOURCE.read_bytes()
    notebook = json.loads(source_bytes.decode("utf-8"))
    original = notebook["cells"]
    cleaned: list[dict] = []

    def add_markdown(text: str) -> None:
        cleaned.append(markdown(text))

    def add_original(index: int) -> None:
        cleaned.append(copy.deepcopy(original[index]))

    def add_code(start: int, end: int) -> None:
        for index in range(start, end + 1):
            if original[index]["cell_type"] == "code":
                add_original(index)

    add_markdown(r"""
# Part B: Deep Q-Network Control of the Pendulum

**Group members:** Khambhati Moiz Huzefa (P2508625) and Jerome Loke (P2510707)  
**Class:** DAAA/FT/2B/23

## 1. Problem, Objectives and Experimental Plan

The Gym 0.17.3 `Pendulum-v0` environment is used to comply with the prescribed
coursework environment and legacy API. The agent observes the pendulum state and
applies torque to swing it upright and maintain control. Because DQN produces one
Q-value per discrete action, the continuous torque interval $[-2,2]$ is replaced
by a finite torque grid.

| Component | Definition |
|---|---|
| Raw state | $[\cos(\theta),\sin(\theta),\dot{\theta}]$ |
| Network input | $[\cos(\theta),\sin(\theta),\dot{\theta}/8]$ |
| Original action | Continuous torque in $[-2,2]$ |
| DQN action | Index mapped to one torque-grid value |
| Reward | Negative cost for angle error, angular velocity and torque |
| Balance criterion | Absolute angle error no greater than $15^\circ$ |
| Episode horizon | 200 timesteps |

Rewards are non-positive, so returns closer to zero indicate better control.
Raw environment rewards are used for every reported result; multiplication by
0.1 is used only for network training.

The required conditions are default gravity ($g=10$), free-fall ($g=0$),
anti-gravity ($g=-10$), and supergravity ($g=15$).

### Research questions

1. Does Standard DQN with discretised torque outperform matched random control?
2. How does torque-grid resolution affect control under a fixed training budget?
3. How do Standard, Double, Dueling and Dueling Double DQN compare?
4. How does the selected configuration perform under the four required gravities?

### Workflow

Environment formulation $\rightarrow$ Standard-DQN viability $\rightarrow$
torque-grid screen $\rightarrow$ DQN-variant comparison $\rightarrow$ repeated
trials $\rightarrow$ four-gravity training $\rightarrow$ held-out evaluation.
""")

    add_markdown(r"""
## 2. DQN Formulation and Modifications

### 2.1 Torque discretisation

For $N$ actions, action index $i$ maps to

$$u_i=-2+\frac{4i}{N-1},\qquad i=0,\ldots,N-1.$$

The study compares 5, 9 and 11 evenly spaced actions. A coarse grid reduces the
number of action values to learn but restricts corrective precision; a finer grid
offers more choices but can require more experience under the same budget.

### 2.2 Standard DQN

The normalised three-dimensional state passes through two 128-unit ReLU layers,
followed by one linear Q-value per torque action. Greedy selection uses
$a_t=\arg\max_a Q_{\mathrm{online}}(s_t,a)$. Experience replay reduces temporal
correlation, epsilon-greedy exploration discovers swing-up sequences, and a
periodically updated target network stabilises learning. The Standard-DQN target is

$$y_t=\tilde r_t+\gamma(1-d_t)\max_{a'}Q_{\mathrm{target}}(s_{t+1},a'),$$

where $\tilde r_t=0.1r_t$. The online network minimises Huber loss between this
target and $Q_{\mathrm{online}}(s_t,a_t)$.
""")
    add_original(33)
    add_original(34)
    add_markdown(r"""
### 2.3 Double and Dueling modifications

Standard DQN can overestimate action values because the maximum target estimate
both selects and evaluates the next action. Double DQN separates these operations:

$$a^*=\arg\max_{a'}Q_{\mathrm{online}}(s_{t+1},a'),$$
$$y_t^{\mathrm{Double}}=\tilde r_t+\gamma(1-d_t)
Q_{\mathrm{target}}(s_{t+1},a^*).$$

Dueling DQN separates state value $V(s)$ from action advantages $A(s,a)$:

$$Q(s,a)=V(s)+A(s,a)-\frac{1}{|\mathcal A|}\sum_{a'}A(s,a').$$

Dueling Double DQN combines the Dueling network with the Double-DQN target.
Standard DQN is implemented and validated first; these variants are investigated
only afterwards as DQN improvements.
""")
    add_original(51)
    add_original(52)
    add_markdown(r"""
| Variant | Network | Bootstrap target |
|---|---|---|
| Standard DQN | Dense | Standard DQN |
| Double DQN | Dense | Double DQN |
| Dueling DQN | Value-advantage streams | Standard DQN |
| Dueling Double DQN | Value-advantage streams | Double DQN |
""")

    add_markdown("## 3. Unified Implementation and Verification\n\n### 3.1 Configuration and reproducibility")
    add_code(64, 72)
    add_markdown(r"""
The configuration controls the network type and target calculation while keeping
the environment, replay, optimiser and evaluation pipeline shared. Each independent
training run resets Python, NumPy, TensorFlow, the environment and action-space
seeds before constructing the agent. The environment helper applies the requested
gravity while retaining the 200-step Gym horizon.

### 3.2 State preprocessing and torque mapping
""")
    add_code(75, 81)
    add_markdown(r"""
Angular velocity is divided by 8 to bring all inputs to a similar numerical range.
The selected Q-value index is mapped to an evenly spaced valid torque before
calling `env.step`.

### 3.3 Replay, networks and learning targets
""")
    add_code(84, 99)
    add_markdown(r"""
Replay stores $(s_t,a_t,\tilde r_t,s_{t+1},d_t)$. Standard and Dueling networks
share the same hidden width, and the target helper switches only the intended
Standard- versus Double-DQN calculation.

### 3.4 Agent, training, evaluation and checkpoints
""")
    add_code(102, 121)
    add_markdown(r"""
Training uses epsilon-greedy actions, replay warm-up, periodic gradient updates and
target synchronisation. Evaluation is always greedy: it stores no transitions and
does not change weights or exploration state. The verification cell checks shapes,
finite values, replay sampling, target calculations and checkpoint reconstruction.
""")

    add_markdown(r"""
## 4. Experimental Methodology

| Stage | Comparison | Training seeds | Evaluation seeds | Purpose |
|---|---|---:|---:|---|
| Viability | Standard DQN vs random | 1 | 5 | Demonstrate learned control |
| Torque grid | 5, 9, 11 actions | 1 | 10 | Screen action resolution |
| Variant screen | Four DQN variants | 1 | 10 | Inspect preliminary pattern |
| Repeated confirmation | Four DQN variants | 3 | 10 | Measure learning reliability |
| Gravity study | Four gravities | 3 per gravity | 10 validation | Select checkpoints |
| Final evaluation | Selected DQN vs random | Selected models | 30 held-out | Assess generalisation |

### Metrics and selection rule

Mean greedy return is the primary selection metric. Supporting metrics, in order,
are lower variation across trained agents, higher upright proportion, lower mean
angle error and lower torque effort. Learning speed is a secondary diagnostic.
Training-seed variation measures whether a configuration learns reliably;
evaluation-seed variation measures how a fixed policy handles different initial
states.

### Scope of optimisation

This is **scoped configuration optimisation**, not an exhaustive hyperparameter
search. Action count, network type and target type are experimentally investigated.
Learning rate, discount factor, batch size, replay capacity and warm-up, update
intervals, exploration schedule, hidden width, reward scale and gradient clipping
are controlled so comparisons isolate the intended changes.
""")
    add_code(134, 134)

    add_markdown(r"""
## 5. Standard DQN Viability

The random policy and Standard DQN use the same default gravity, nine-action grid,
200-step horizon and evaluation seeds. Standard DQN is trained first to satisfy the
required DQN demonstration before any architectural improvement is considered.
""")
    add_code(140, 140)
    add_code(144, 144)
    add_code(141, 141)
    add_markdown("### 5.1 Training behaviour and greedy evaluation")
    add_code(147, 156)
    add_markdown(r"""
### Standard DQN viability finding

Standard DQN achieved a mean greedy return of $-189.0$ versus $-1266.1$ for random
control. Upright proportion increased from 4.0% to 81.6%, while mean angle error
fell from 2.127 to 0.294 radians. Because the comparison is matched on environment,
action grid, horizon and evaluation seeds, it clearly demonstrates **Standard DQN
viability**. The initial viability agent uses one training seed; learning reliability
is addressed by repeated trials in Section 6.
""")

    add_markdown(r"""
## 6. Systematic Configuration Study

### 6.1 Torque-grid screen

Standard DQN compares 5, 9 and 11 torque actions under one common seed and budget.
Only action resolution changes.
""")
    add_code(162, 170)
    add_markdown(r"""
Five actions recorded the highest mean greedy return ($-151.2$), narrowly ahead of
nine ($-152.1$) and eleven actions ($-154.3$). Five actions are therefore selected
from this limited screen. Because it relies on a **single training seed**, this is a
practical selection rather than evidence that five actions are universally optimal.

### 6.2 Initial variant screen and repeated confirmation

The four variants are first screened under one common seed, then every variant is
trained independently with seeds 11, 22 and 33. Final ranking uses the repeated
greedy evaluations rather than the strongest individual run.
""")
    add_code(173, 184)
    add_markdown(r"""
### 6.3 Learning speed, stability and selected configuration

Learning speed is measured by the first complete 20-episode rolling mean to reach
$-500$. Across-training-seed variation in greedy return measures learning stability.
""")
    add_code(187, 193)
    add_markdown(r"""
No run reached the predefined learning threshold within 350 episodes, so learning
speed is inconclusive and excluded from ranking. Double DQN achieved the highest
observed repeated-trial mean return ($-107.824$), only about 0.099 above Standard
DQN ($-107.923$). Double DQN with five actions is retained because it ranks first
under the declared rule and supplies the requested DQN modification, but it is
**not conclusively superior** to Standard DQN.
""")

    add_markdown(r"""
## 7. Four-Gravity Investigation

The selected five-action Double DQN is trained from scratch under each required
gravity. Every condition uses a new network and replay buffer, three training seeds,
the same shared budget, and separate greedy validation seeds. No policy is
initialised from another gravity's weights.
""")
    add_code(198, 200)
    add_markdown("### 7.1 Default gravity ($g=10$)")
    add_code(202, 203)
    add_markdown("### 7.2 Free-fall ($g=0$)")
    add_code(206, 207)
    add_markdown("### 7.3 Anti-gravity ($g=-10$)")
    add_code(210, 211)
    add_markdown("### 7.4 Supergravity ($g=15$)")
    add_code(214, 215)
    add_markdown("### 7.5 Cross-gravity validation and checkpoint selection")
    add_code(218, 224)
    add_markdown(r"""
Default gravity learns consistently. Free-fall and anti-gravity obtain stronger
mean returns but each includes an unstable training seed. Supergravity is clearly
the hardest condition, with validation upright proportion around 14.3% and
near-maximum torque use. One checkpoint per gravity is selected using the declared
validation criteria; final held-out seeds are not used for selection.
""")

    add_markdown(r"""
## 8. Final Held-Out Evaluation and Demonstrations

Each selected checkpoint is reconstructed and evaluated greedily on 30 untouched
seeds. The same seeds, five-action grid and episode horizon are used for matched
random-policy comparisons.
""")
    add_code(229, 236)
    add_markdown(r"""
The learned controller strongly exceeds random performance under default,
free-fall and anti-gravity conditions. Under supergravity it also improves on random
return and upright proportion, but its final upright proportion is only 15.62%.
Therefore, supergravity was investigated fully but the policy did not achieve satisfactory balancing under the shared configuration.

### 8.1 Return distributions
""")
    add_code(239, 240)
    add_markdown(r"""
### 8.2 State and control diagnostics

For each gravity, the held-out episode nearest the median return is used for the
trajectory plots; aggregate tables continue to use all 30 episodes. Angle error,
angular velocity, applied torque, upright streaks, control effort and action
smoothness show how the policies produce their returns rather than treating return
as the only evidence.
""")
    add_code(242, 261)
    add_markdown(r"""
### 8.3 Demonstration videos

One greedy video per gravity is generated from a dedicated seed. Videos are
qualitative demonstrations only and do not affect model selection or statistical
evaluation.
""")
    add_code(263, 264)
    add_markdown(r"""
### 8.4 Independent saved-weight verification

Each gravity-specific file is loaded into a newly constructed agent and checked for
five finite Q-values and a complete 200-step greedy episode.
""")
    add_code(267, 269)

    add_markdown(r"""
## 9. Discussion, Limitations and Conclusion

### 9.1 Strength of the findings

| Question | Finding | Strength of evidence |
|---|---|---|
| Is discretised DQN viable? | Standard DQN clearly exceeds matched random control | Strong initial viability evidence |
| Which grid should be used? | Five actions ranked first in the screen | Limited by one training seed |
| Which DQN variant ranked first? | Double DQN narrowly ranked first | Inconclusive versus Standard DQN |
| How does gravity affect control? | Strong control in three conditions; weak supergravity balancing | Repeated training and 30 held-out seeds |

The five-action grid gives a compact action space, but its small advantage over
finer grids is not decisive. Double DQN similarly matches rather than clearly
surpasses Standard DQN. The Dueling variants perform worse under the shared small
action-space configuration and budget; this is not a general verdict on Dueling
networks.

Gravity changes the transition dynamics substantially. Default, free-fall and
anti-gravity checkpoints learn useful balancing policies. Supergravity saturates
the available torque frequently and remains difficult, showing that a configuration
selected under default gravity need not transfer as an optimal design choice to
stronger dynamics.

### 9.2 Limitations and future work

| Limitation | Appropriate future improvement |
|---|---|
| Torque grids were screened with one training seed | Repeat every grid across more independent seeds |
| Three seeds cannot resolve tiny architectural differences | Use more runs and report uncertainty intervals |
| The $-500$ learning threshold was unreachable | Use a reachable preregistered threshold or learning-curve area |
| One validation-selected checkpoint represents each gravity | Evaluate every independently trained agent on final seeds |
| Shared settings do not balance reliably under $g=15$ | Tune grid, exploration, learning rate and budget specifically for supergravity |

### 9.3 Conclusion

This work successfully implements Standard DQN for Pendulum by discretising the
continuous torque range and demonstrates clear viability against matched random
control. A scoped study selects five torque actions and Double DQN under a declared
ranking rule, while the negligible margin over Standard DQN is reported honestly.
Gravity-specific policies balance effectively under default, zero and anti-gravity
dynamics. The supergravity policy remains better than random but does not balance
reliably, identifying a concrete limit of the shared setup rather than overstating
success. Overall, the evidence supports discretised DQN as a viable Pendulum
controller within the stated experimental scope.

## References

- Mnih, V., Kavukcuoglu, K., Silver, D., et al. (2015). *Human-level control through deep reinforcement learning*. *Nature, 518*, 529-533. https://doi.org/10.1038/nature14236
- van Hasselt, H., Guez, A., & Silver, D. (2016). *Deep reinforcement learning with Double Q-learning*. *Proceedings of the AAAI Conference on Artificial Intelligence, 30*(1). https://doi.org/10.1609/aaai.v30i1.10295
- Wang, Z., Schaul, T., Hessel, M., van Hasselt, H., Lanctot, M., & de Freitas, N. (2016). *Dueling network architectures for deep reinforcement learning*. *Proceedings of ICML*, 1995-2003. https://proceedings.mlr.press/v48/wangf16.html
- OpenAI Gym. (n.d.). *Pendulum environment source, Gym 0.17.3*. https://github.com/openai/gym/blob/0.17.3/gym/envs/classic_control/pendulum.py
""")

    code_count_original = sum(cell["cell_type"] == "code" for cell in original)
    code_count_cleaned = sum(cell["cell_type"] == "code" for cell in cleaned)
    if code_count_cleaned != code_count_original:
        raise RuntimeError(
            f"Code-cell loss: original={code_count_original}, cleaned={code_count_cleaned}"
        )

    notebook["cells"] = cleaned
    notebook.setdefault("metadata", {})["cleanup"] = {
        "source_notebook": SOURCE.name,
        "source_sha256": hashlib.sha256(source_bytes).hexdigest(),
        "method": "Narrative consolidation with all original code cells preserved",
    }
    OUTPUT.write_text(
        json.dumps(notebook, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
    )

    print(f"Created {OUTPUT.name}")
    print(f"Cells: {len(original)} -> {len(cleaned)}")
    print(f"Code cells preserved: {code_count_cleaned}")


if __name__ == "__main__":
    main()
