# Pendulum Reinforcement Learning

A group project investigating how Deep Q-Networks (DQNs) learn to swing up and balance an inverted pendulum under four gravity conditions. It adapts DQN to the continuous-torque Gym environment by discretising the action space.

**Technologies:** Python, TensorFlow, Keras, OpenAI Gym, NumPy, pandas, Matplotlib, ImageIO, Pillow

**Academic module:** Deep Learning — Singapore Polytechnic (group project)

## Approach

- Implement a unified agent with experience replay, a target network and epsilon-greedy exploration.
- Compare Standard, Double, Dueling and Dueling Double DQN against a random-policy baseline.
- Run an 81-trial factorial study over torque discretisation, learning rate and exploration decay, then compare architectures with independent seeds.
- Train a separate checkpoint per gravity condition and evaluate each selected model across 30 unseen initial-state seeds.

## Results

Standard DQN ranked first under the notebook's architecture selection rule, using nine discrete torque actions, a learning rate of 0.0003 and 40,000 epsilon-decay steps.

| Gravity condition | Mean return | Mean upright proportion |
| --- | ---: | ---: |
| Default (g = 10) | -168.5 | 84.9% |
| Zero (g = 0) | -52.0 | 89.0% |
| Anti-gravity (g = -10) | -60.0 | 89.2% |
| Supergravity (g = 15) | -221.2 | 83.3% |

These are recorded held-out results for the four selected checkpoints; all exceeded the predefined 50% mean upright-proportion criterion. Supergravity required more control effort. The findings apply to the tested environment, action discretisation and experimental settings.

## Repository structure

- [partB.ipynb](partB.ipynb) — agent implementation, tuning, comparison and evaluation.
- [partB_HTML.html](partB_HTML.html) — exported notebook.
- [saved_models/](saved_models/) — four validation-selected gravity-specific DQN weights.
- [demonstration_videos/](demonstration_videos/) — recorded policy demonstrations.
- [DELE CA2 GANs, VAEs, DQNs.pdf](DELE%20CA2%20GANs%2C%20VAEs%2C%20DQNs.pdf) — accompanying project document.

## Getting started

Replicate the recorded environment in an isolated Python 3.8.20 environment. The notebook uses the legacy Gym `Pendulum-v0` API rather than Gymnasium's current reset/step signatures.

```bash
python -m pip install tensorflow==2.10.1 gym==0.17.3 numpy==1.23.5 pandas==1.5.3 matplotlib imageio imageio-ffmpeg pillow jupyter
jupyter notebook partB.ipynb
```

Legacy Gym may require compatible package-build tools. Python and package compatibility can vary by platform; prefer the recorded versions rather than upgrading Gym or TensorFlow independently.

Running the notebook end to end regenerates the training experiments and may take substantial time. For local checkpoint-only evaluation, the notebook expects a `saved_models/gravity_models/` directory, whereas the supplied checkpoints are directly inside `saved_models/`. Copy the four weight files into the expected subdirectory before reconstructing the corresponding agent and loading them. Intermediate checkpoints are not included. The exported notebook and demonstration videos can be viewed without retraining.
