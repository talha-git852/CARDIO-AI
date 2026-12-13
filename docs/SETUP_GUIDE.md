# Setup Guide (start to finish)

This is the short path. Details are in `KAGGLE_GUIDE.md` and `STREAMLIT_GUIDE.md`.

## A. Train the model on Kaggle

1. Create a Kaggle dataset from the project code. Zip the project folder (without `.venv*` and without `artifacts/cardio_model.joblib`, which is large) and upload it with **Datasets, New Dataset**.
2. Add the Cardiovascular Disease dataset (`cardio_train.csv`) as a second input.
3. Create a new notebook. Use **File, Import Notebook** and select `notebooks/CARDIO_AI_Kaggle_Train.ipynb`.
4. Add both datasets with **Add Input**. No GPU is needed.
5. Run the cells from top to bottom, one by one. Read each output before you continue. Step 0 prints the library versions. Write them down.
6. After Step 11 prints `Artifact check passed.`, download `cardio_ai_artifacts.zip` from the **Output** panel. If the panel is empty, use **Save Version, Save and Run All** and download from the saved version.

## B. Run the app on your computer

1. Install Python 3.11, 3.12 or 3.13.
2. Open the project folder in a terminal and create an environment:

   ```bash
   python3.11 -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Unzip `cardio_ai_artifacts.zip` and copy its five files into the `artifacts/` folder:
   `cardio_model.joblib`, `model_metadata.json`, `feature_schema.json`, `model_metrics.json`, `training_summary.json`.
4. Check the files: `python scripts/check_artifacts.py`
5. Start the app: `python -m streamlit run app/main.py`
6. Open http://localhost:8501.

## C. If you trained again

The Model Performance and Feature Importance tabs read two files from `reports/results/`. After a new training run, download `validation_comparison.json` and `permutation_importance.csv` from Kaggle (`/kaggle/working/CARDIO-AI/reports/results/`) and replace the files in the project. The test metrics update by themselves because they are inside `artifacts/model_metrics.json`.

## Rule that must not be broken

The scikit-learn version on your computer must match the version used for training (`artifacts/model_metadata.json`, key `library_versions`). Otherwise the model file may not load.
