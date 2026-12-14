# Bridge SHM Lab (CE170A Homework 2, Section S6)

This is the browser-based simulator that students use in Question 2 of the CE170A-2 assignment (Section S6 of the supplement). The folder is a frozen snapshot of the version deployed in Fall 2026, so the assignment can still be reproduced if the live site changes.

- **Live version:** https://kurtsoncco.github.io/AI4CEE/courses/ce170a/hw2/app/
- **Development repository:** https://github.com/KurtSoncco/AI4CEE

## Run it locally

The page loads its scripts as ES modules, so it needs a local web server; opening `index.html` directly will not work.

```bash
cd software/bridge-shm-lab/app
python3 -m http.server 8000
# open http://localhost:8000
```

Everything runs in the browser. There is no login, no API key and no network access; Plotly 2.35.2 is bundled.

## What it does

- Precomputed moving-load finite-element results for a predefined 2D truss, under three load cases: Passenger Cars, Public Transit Bus and Heavy Traffic Jam.
- Click to place up to eight sensors (displacement, accelerometer, strain) at joints or member midpoints.
- A rule-based design critic, plus a **Copy LLM prompt** button. The prompt asks a GenAI model for Socratic critique rather than an optimal layout.
- Exports JSON and markdown evidence for the student memo, and includes the AI-literacy reflection.

## Contents

```
app/      Student-facing static web app (HTML/CSS/JS, precomputed results)
engine/   Instructor-side Python engine used to generate the results
          shm_engine.py   truss model and moving-load analysis (anastruct, NumPy)
          precompute.py   regenerates bridge_results.json / bridge_data.js
          app.py          optional Streamlit interface
```

To regenerate the precomputed results:

```bash
cd engine
python3 -m venv .venv && .venv/bin/pip install anastruct numpy
.venv/bin/python precompute.py
```

## Background readings for Question 1

These are listed in the assignment. Students accessed them through the course site; readers outside the course can find them by title:

1. National Transportation Safety Board, *Collapse of I-35W Highway Bridge, Minneapolis, Minnesota, August 1, 2007* (Highway Accident Report), pp. 1–21.
2. R. Ballarini and T. Okazaki, "The Infamous Gusset Plates."
3. Modares and Waksmanski, "Overview of Structural Health Monitoring for Steel Bridges."

## License

The lab code is under the MIT License (`LICENSE`). Plotly.js is under its own MIT license (`app/PLOTLY_LICENSE`).
