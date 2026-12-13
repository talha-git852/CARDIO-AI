import subprocess, sys
from pathlib import Path
subprocess.run([sys.executable,"-m","streamlit","run",str(Path(__file__).resolve().parents[1]/"app"/"main.py")],check=True)
