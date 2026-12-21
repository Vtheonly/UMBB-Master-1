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

Open each notebook in its own folder and run from the first cell. Keep Code and Resources together. The [APDS projects](APDS/) read [datasets](../Resources/APDS/Datasets/) by project name. The [TAI labs](TAI/) share [40 images](../Resources/TAI/Datasets/LabImages/). For TP3, start in the notebook directory. For batch execution use `python scripts/execute_notebooks.py` from Code.

## Confirmed homework

- [Tutorial 03 · student simulation](APDS/03_Student_Simulation_Analytics/main.ipynb)
- [Tutorial 05 · Titanic preprocessing and modeling](APDS/08_Data_Preprocessing_and_Modeling/notebooks/02_titanic_end_to_end_pipeline.ipynb)

The numbered projects retain their imports and entry points. The combined tree uses the full lab snapshot 1b81012 and the two completed assignments from bedae7b. The assignment-only branch omitted unrelated courses intentionally. Earlier development notes and previous outputs remain in the lab history backup.
