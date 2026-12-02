# How early can we predict student dropout?

Learning project due October 25, 2026.

Question: How much does first-semester information improve prediction of student outcomes compared with enrollment information alone?

## Start here

Open this folder in VS Code, open `01_understand_the_data.ipynb`, and select `.venv/Scripts/python.exe` as the notebook kernel. The Microsoft Python and Jupyter VS Code extensions are needed to use notebooks in VS Code.

Run the cells one at a time. Stop at the exercise and write your own answers before continuing to modeling.

## Data and provenance

- Kaggle listing: https://www.kaggle.com/datasets/satyajeetbedi/students-dropout-and-academic-success
- Original source: https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success
- Authors: Realinho, Vieira Martins, Machado, and Baptista (2021).
- DOI: https://doi.org/10.24432/C5MC89
- License: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The included CSV is unchanged from the original UCI download.

The local `data/raw/data.csv` was downloaded from the original UCI archive, not from Kaggle. Before submission, obtain the Kaggle copy and compare its contents with this source file to confirm that the final project uses the requested Kaggle dataset. Do not describe the local file as downloaded from Kaggle.

Initial checks of the downloaded file: 4,424 students, 36 input columns plus `Target`, no empty cells, and no exact duplicate rows. No empty cells does not rule out coded unknown values or other quality problems. The file uses semicolons as separators.

SHA256: `3ef126de5cefff26eb11fbb4237f1a1401cb64b488e2f1d598c23cedeb4c45ae`

## Planned experiment

Keep all three recorded outcomes: Dropout, Enrolled, Graduate. Enrolled is an unresolved status at the observation point, not proof of eventual graduation or dropout.

Reserve a stratified test set before exploring feature/outcome relationships. Use cross-validation within the training set to compare a dummy baseline, logistic regression, and random forest. Fit preprocessing only within training folds using pipelines. Evaluate macro F1 and per-class precision/recall; discuss dropout recall and false alarms. Use the same folds for both feature sets. Keep the test set untouched until the design is fixed.

Verify measurement timing before choosing enrollment-time features: the presence of a column does not prove it was available at enrollment. Exclude second-semester results from both experiments. Exclude first-semester results from the enrollment-only experiment. Identify uncertain-timing variables explicitly rather than silently assuming availability.

The dataset comes from one institution in Portugal. Results do not establish performance at our university or show that a predictor causes dropout. A literature review and additional contribution would be needed to assess publication potential.
