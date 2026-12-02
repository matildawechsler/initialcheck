# Visual search with many targets in mind: A successful replication of Drew, Boettcher, and Wolfe (2017)

Data, analysis code, and experiment code for a direct replication of Drew, Boettcher, and Wolfe (2017), "One visual search, many memory searches: An eye-tracking investigation of hybrid search," *Journal of Vision*, 17(11):5.

- Source repository: https://github.com/jodeleeuw/219-2026-replication
- Pre-registration: https://osf.io/b58mc/
- OSF project: https://osf.io/k9c8h/
- Experiment demo (no eye tracking or data collection): https://jodeleeuw.github.io/219-2026-replication/experiment/

## Files

- `data.zip`: Raw data for all 38 participants, one jsPsych JSON file per participant (`analysis/data/data-<participant_id>.json`). Participant IDs are random strings. Each file holds every trial, including Tobii eye-tracking samples (`tobii_data`), calibration and validation data, memorization and recognition-test responses, and visual search responses.
- `analysis.zip`: Manuscript source with all analyses (`analysis/manuscript.qmd`, a Quarto document in R), references, citation style, the Quarto preprint template, the stimulus images used in figures, and a trial-sequence figure.
- `experiment.zip`: jsPsych source for the experiment (`experiment/src/experiment.js`) and a demo version without eye tracking (`experiment/src/demo.js`), stimulus images, and helper scripts that generated the search displays and image assignments.

## Reproducing the analysis

1. Unzip all three archives into the same folder. This recreates the `analysis/` and `experiment/` directories, plus an empty `.here` file that marks the project root for the R `here` package.
2. Install R, Quarto, and the R packages `here`, `dplyr`, `jsonlite`, `tidyr`, `osfr`, `ggplot2`, `stringr`, `purrr`, `afex`, `ggpath`, `patchwork`, `ragg`, `knitr`, and `rmarkdown`.
3. From the top-level folder, run `quarto render analysis/manuscript.qmd`.

## Running the experiment

From the `experiment/` folder, run `npm install` and then `npm run demo`. See `experiment/README.md` for details.
