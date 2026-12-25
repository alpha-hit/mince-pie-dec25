import os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import ENTRY

def test_entry():
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    print(len(ENTRY), "chars")

def test_run_writes_entry():
    with tempfile.TemporaryDirectory() as td:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=td)
        out = subprocess.run([sys.executable, "main.py"], capture_output=True, text=True, env=env,
                             cwd=os.path.dirname(os.path.abspath(__file__)))
        assert out.returncode == 0, out.stderr
        assert open(os.path.join(td, "entry.txt"), encoding="utf-8").read().strip() == ENTRY

if __name__ == "__main__":
    test_entry(); test_run_writes_entry(); print("OK")
