# APDS and TAI labs

Run these commands from the root of the image-processing-data-science branch.

```bash
cd Code
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
python scripts/verify_repo.py
python scripts/check_wikilinks.py ../Obsidian/APDS-TAI
jupyter lab
```

Open each notebook in its own folder and run from the first cell. The [APDS projects](APDS/) read [datasets](APDS/Datasets/) by project name. The [TAI labs](TAI/) share [40 images](TAI/Datasets/LabImages/). For TP3, start in the notebook directory. For batch execution use `python scripts/execute_notebooks.py` from Code.

## Find the data from Code

```bash
find APDS/Datasets TAI/Datasets -type f | sort
```

- [APDS](APDS/Datasets/) includes patients, raw inventory, hospital tables, medical data, both Titanic CSVs and [Algerian companies](APDS/Datasets/Algerian_Companies_Dataset.csv). Scikit-learn supplies Iris and the breast cancer dataset offline. Projects 03, 04 and 07 generate their own records.
- [TAI](TAI/Datasets/) includes the 40 shared lab images and the instructor image sets used by Originals.

## Confirmed homework

- [Tutorial 03 · student simulation](APDS/03_Student_Simulation_Analytics/main.ipynb)
- [Tutorial 05 · Titanic preprocessing and modeling](APDS/08_Data_Preprocessing_and_Modeling/notebooks/02_titanic_end_to_end_pipeline.ipynb)

## Instructor exercises

The [APDS worksheets](APDS/Originals/) contain blanks for students to complete. The batch runner lists these separately. Fill in the missing steps in Jupyter before running them end to end.

Run the [TAI exercises](TAI/Originals/) from Code with `python TAI/Originals/TP02_Exo05.py`, for example. These adaptations read shared course images and save results under `TAI/outputs/` in a folder named after each exercise. They work without a graphical desktop.
