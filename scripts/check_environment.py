import sys, importlib.metadata as md
print("Python:",sys.version)
for package in ["numpy","pandas","scikit-learn","joblib","matplotlib","streamlit","pytest"]:
    try: print(package,md.version(package))
    except md.PackageNotFoundError: print(package,"not installed")
