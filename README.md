# GenAI-Integrated Assignments for Undergraduate Civil & Environmental Engineering

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25309903.svg)](https://doi.org/10.5281/zenodo.25309903)

Supplemental materials for:

> Houng, S. E., K. W. Soncco Sinchi, L. Ceferino, M. Hallal, A. Athanasopoulos-Zekkos, M. L. Delle Monache, C. Gerlein-Safdi, K. Soga, and Z. Wang. "Rethinking Assignments in Civil & Environmental Engineering Education in the Age of Generative AI: Guidelines and Examples." *Journal of Civil Engineering Education* (under review).

This archive contains seven assignments from six undergraduate courses at UC Berkeley. Each one was redesigned to use generative AI (GenAI) while keeping its original learning objectives. They were deployed in Spring and Fall 2026. Instructors may reuse and adapt them under the license below.

## Contents

```
supplemental/
  Supplemental_Material.pdf        Full supplemental document (S1–S9), identical to the ASCE Library version
assignments/                       Each assignment as a standalone file; S-numbers match the supplement
  S1_CE120_Structural_Engineering.pdf
  S2_CE193_Probability_and_Risk_Analysis.pdf
  S3_CE155_Transportation_Systems_Engineering.pdf
  S4_CE103_Introductory_Hydrology_Coding_Lab.pdf
  S5_CE170A-1_Disaster_Risk_and_Engineering_Philosophy.pdf
  S6_CE170A-2_Bridge_Design.pdf
  S7_CE175_Soil_Classification.pdf
survey/
  CE120_survey_form.pdf            End-of-assignment student survey (five Likert items + written reflection)
figures/
  roof_framing_plan.{pdf,svg,png}  Roof framing plan used in S1 (CE120), with the script that draws it
software/
  bridge-shm-lab/                  Browser-based Bridge SHM Lab used in S6 (CE170A Quiz 1), runnable offline
CITATION.cff
LICENSE
```

The supplemental document contains:

| Section | Content |
|---|---|
| S1–S7 | Full text of the seven GenAI-integrated assignments |
| Table S1 | Guidelines adopted in each assignment and where they appear |
| Fig. S1 | CE120 reflection survey as presented to students |
| S8 | Coding of the written survey responses (Tables S2–S4, including all 52 de-identified responses) |
| S9 | Lessons learned across cases |

## Bridge SHM Lab (S6)

Question 2 of the CE170A Quiz 1 (S6) runs in a browser-based simulator built for the course. A frozen copy is in `software/bridge-shm-lab/`, with instructions for running it locally. The live version is at https://kurtsoncco.github.io/AI4CEE/courses/ce170a/hw2/app/. Full titles of the S6 readings are listed in `software/bridge-shm-lab/README.md`.

## Readings for S5

Question 2 of the CE170A Assignment 1 (S5) asks students to read two papers, which are not redistributed here:

- Moehle, J., and G. G. Deierlein. 2004. "A framework methodology for performance-based earthquake engineering." *Proc., 13th World Conference on Earthquake Engineering*, Paper No. 679. Vancouver, Canada.
- Hollnagel, E., and Y. Fujita. 2013. "The Fukushima disaster: Systemic failures as the lack of resilience." *Nuclear Engineering and Technology* 45 (1): 13–20. https://doi.org/10.5516/NET.03.2011.078

## Levels of permitted GenAI use

Each sub-question is labeled with the level of GenAI use it allows:

| Label | Meaning |
|---|---|
| **NAI** | No AI: solve on your own (general concept questions only, where stated) |
| **PAI** | Partial AI: GenAI allowed in a restricted role (e.g., tutor, or critiquing a provided GenAI solution) |
| **FAI** | Full AI: GenAI use without restriction; students document and verify all output |

Where a model is named, it is Gemini 3.0 Flash (as of May 2026), available free through the university account.

## Student data

The survey was de-identified under the UC Berkeley Office for Protection of Human Subjects "Not Human Subjects Research" pathway. The 52 written responses appear in Table S4 of the supplement. The individual Likert-scale responses are not included here; they are available from the corresponding author on request.

## How to cite

If you use or adapt these materials, please cite both the article and this archive:

> Houng, S. E., et al. 2026. *GenAI-integrated assignments for undergraduate civil and environmental engineering: Supplemental materials* (Version 1.2). Zenodo. https://doi.org/10.5281/zenodo.25309903

GitHub's "Cite this repository" button also generates a citation from `CITATION.cff`.

## Acknowledgments

We thank Professor Matthew DeJong (UC Berkeley) for his support of the CE120 Structural Engineering assignment (S1). The CE193 assignment (S2) is adapted from the CE193 lecture notes prepared by Professor Armen Der Kiureghian. We thank Sunghyun Kim and Paola Lorusso (UC Berkeley) for their help in creating the CE170A assignments (S5 and S6). We also thank Professor Michael Cassidy for reviewing the CE155 Transportation Systems Engineering assignment (S3) and for permission to share it.

## License


The assignments, survey form and supplemental document are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/), with these exceptions:

- **NAI / PAI / FAI icons.** The "AI assignment logos" in the assignments are adapted from "Logos for transparent use of artificial intelligence" by Martine Peters and are licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), as noted on each assignment. Reuse of the icons must follow that license.
- **Bridge SHM Lab code** (`software/bridge-shm-lab/`) is under the MIT License; the bundled Plotly.js keeps its own MIT license.
- **Third-party material** reproduced or linked in the assignments, such as code tables, figures, videos or readings, remains under its original copyright and is credited where it appears.

## Contact

Kurt Walter Soncco Sinchi, Department of Civil and Environmental Engineering, UC Berkeley (kurtwal98@berkeley.edu)
