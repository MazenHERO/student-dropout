"""Build the introductory notebook using only Python's standard library."""
import json
from pathlib import Path

cells = []

def markdown(text):
    cells.append({'cell_type': 'markdown', 'metadata': {}, 'source': text.splitlines(keepends=True)})

def code(text):
    cells.append({'cell_type': 'code', 'metadata': {}, 'execution_count': None, 'outputs': [], 'source': text.splitlines(keepends=True)})

markdown('''# Lesson 1: Understand the student dataset

**Goal:** load the data, explain what a row means, and inspect the outcomes.

Our eventual question: how much does first-semester information improve predictions compared with enrollment information alone?

Today we inspect structure and labels. We will reserve a test set before exploring relationships between inputs and outcomes.

Data: [Kaggle listing](https://www.kaggle.com/datasets/satyajeetbedi/students-dropout-and-academic-success), originally published by [Realinho et al. (2021), UCI](https://doi.org/10.24432/C5MC89), CC BY 4.0. This local file was obtained from UCI; see README for provenance and the planned Kaggle comparison.
''')
markdown('''## 1. Import pandas and load the CSV

`pd` is a short alias for pandas. A **DataFrame** is a table with named columns.

`sep=";"` matters: this file separates fields using semicolons. The default comma separator would read it incorrectly.
''')
code('''from pathlib import Path
import pandas as pd

# Support VS Code running from either the project or its parent folder.
DATA_PATH = Path("data/raw/data.csv")
if not DATA_PATH.exists():
    DATA_PATH = Path("student-dropout/data/raw/data.csv")
if not DATA_PATH.exists():
    raise FileNotFoundError("Open the student-dropout folder in VS Code first.")

df = pd.read_csv(DATA_PATH, sep=";")
df.head()
''')
markdown('''## 2. What does one row represent?

Each row represents one student. The input columns are called **features**. The column we want to predict is the **target**.

Here, `Target` records one of three outcomes: `Dropout`, `Enrolled`, or `Graduate`. `Enrolled` does not mean the student will definitely graduate: their outcome is unresolved at the observation point.
''')
code('''print("Students:", df.shape[0])
print("Total columns:", df.shape[1])
print("Input columns:", df.shape[1] - 1)
print("\u005cnColumn names:")
print(df.columns.tolist())
''')
markdown('''## 3. Inspect data quality

`info()` shows column types and non-null counts. `isna()` checks for missing values. `duplicated()` checks whether entire rows repeat.

An integer column can still encode categories: course codes are labels, not measurements. We will consult the original data dictionary before preprocessing. Coded values such as "unknown" also need separate inspection.
''')
code('''df.info()
print("Missing cells:", int(df.isna().sum().sum()))
print("Exact duplicate rows:", int(df.duplicated().sum()))
''')
markdown('''## 4. Count the outcomes

`value_counts()` counts students in each category. `normalize=True` gives proportions instead of counts.

If one outcome is much more common, a model can obtain a misleadingly high accuracy by repeatedly predicting it. Later, we will measure performance for each class.
''')
code('''outcome_summary = pd.DataFrame({
    "students": df["Target"].value_counts(),
    "percentage": df["Target"].value_counts(normalize=True).mul(100).round(2),
})
outcome_summary
''')
code('''import matplotlib.pyplot as plt

ax = outcome_summary["students"].plot.bar(color=["#427aab", "#db8c48", "#599c87"])
ax.set(title="Recorded student outcomes", xlabel="Outcome", ylabel="Number of students")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()
''')
markdown('''## 5. Your first checkpoint

Answer in your own words in the cell below:

1. What does one row represent, and what is our target?
2. What percentage of students are labeled Dropout?
3. If we predicted Graduate for every student, what accuracy would we get on this complete dataset? Why would that be insufficient evidence of a useful model?
4. Why must second-semester grades be excluded when making a prediction at enrollment?

This majority-class calculation is a teaching example, not our final test result. Later, the baseline will be learned using training data and evaluated on held-out data.
''')
markdown('''### My answers

1. ...
2. ...
3. ...
4. ...
''')
markdown('''## Next lesson

We will define `X` (input features) and `y` (target labels), reserve a test set, verify which features are available at each prediction time, and build a baseline. No model has been trained in this notebook.
''')

notebook = {
    'cells': cells,
    'metadata': {'kernelspec': {'display_name': 'Python (student-dropout)', 'language': 'python', 'name': 'python3'}, 'language_info': {'name': 'python', 'version': '3.13'}},
    'nbformat': 4,
    'nbformat_minor': 5,
}
for i, cell in enumerate(cells):
    cell['id'] = f'lesson01-{i:02d}'
destination = Path(__file__).parent / '01_understand_the_data.ipynb'
destination.write_text(json.dumps(notebook, indent=2, ensure_ascii=False), encoding='utf-8')
print(destination)
