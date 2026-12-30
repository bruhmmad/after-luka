import subprocess
import sys

scripts = ["get_games.py", "load_games.py", "update_sheet.py"]

for script in scripts:
    print("running", script, flush=True)
    subprocess.run([sys.executable, script], check=True)

print("all done")