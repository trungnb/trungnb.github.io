---
title: "PeriSynth: Labelled Alveolar-Crest Redrawing on Periapical Radiographs"
excerpt: "Team project that redraws the alveolar crest on real periapical radiographs, with a geometric label and a per-image check, to add severe bone-loss examples for a classifier."
collection: portfolio
lang: en
translation_key: portfolio-7-perisynth
date: 2026-11-07
---

**Live URL:** [https://c5-app-t141.perisynth.io.vn](https://c5-app-t141.perisynth.io.vn) (login required)  
**Project:** three-person team project, AI20K Build Phase, Vingroup Applied AI Talent Program (AI in Action), Cohort V; Nov 2026–present  
**Tools:** Python, PyTorch, ONNX Runtime, FastAPI, Next.js, Google Cloud Run  

### Overview
Severe bone loss (%RBL > 33%) is the smallest group in labelled periapical-radiograph data. PeriSynth asks whether locally redrawn alveolar-crest regions on real radiographs, each with a geometric label and a per-image check, can improve a %RBL classifier for that group. Edited images are not for diagnosis.

### Approach
* Segments teeth, CEJ, apex and crest with a U-Net (ONNX), after dentist correction of the DenPAR labels.
* Places the new crest level between CEJ and apex by a geometric rule; that position is the label.
* Redraws the crest with a SPADE cGAN inside a mask; pixels outside the mask must not change.
* An independent measuring model (M3) re-measures the crest shift on every image, with at most three redraw attempts; a dentist reviews the images before export.

### My role
I defined the clinical rules for redrawing the alveolar crest, corrected the DenPAR labels and reviewed sample outputs.

### Current results
Classifier benchmark on the DenPAR Validation set (five seeds; the Testing set is held back): the severe-group %RBL error of branch B (adds cGAN images) minus branch A′ (duplicated real strips) was −0.09, 95% CI [−0.88; 0.72]. The pre-set success rule (FR-012) is not met, so the results do not yet show that redrawn images help more than duplicating real ones. The app has not yet been piloted with real users.
