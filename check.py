from pathlib import Path
from tempfile import TemporaryDirectory
import json
import subprocess
import sys

root = Path(__file__).resolve().parent
spec = json.loads((root / "check.json").read_text(encoding="utf-8"))
command = [sys.executable if item == "{python}" else item for item in spec["command"]]
result = subprocess.run([*command, "sample.json"], cwd=root, check=True, capture_output=True, text=True)
report = json.loads(result.stdout)
assert all(report[key] == value for key, value in spec["expected"].items()), report
invalid = subprocess.run([*command, "check.json"], cwd=root, capture_output=True, text=True)
assert invalid.returncode == 2 and invalid.stderr, "Malformed input was accepted"
print("Sample and invalid input checks passed.")

sample = json.loads((root / "sample.json").read_text(encoding="utf-8"))

def run_case(data, *, error=False, encoding="utf-8"):
    with TemporaryDirectory() as directory:
        fixture = Path(directory) / "case.json"
        if isinstance(data, bytes):
            fixture.write_bytes(data)
        else:
            fixture.write_text(json.dumps(data), encoding=encoding)
        run = subprocess.run([*command, str(fixture)], cwd=root, capture_output=True, text=True)
        if error:
            assert run.returncode == 2, run
            return run.stderr
        assert run.returncode == 0, run.stderr
        return json.loads(run.stdout)


assert run_case({"intervals": [[-3, 1], [2, 4], [8, 10]], "window": [0, 9]}) == {
    "merged": [[0, 1], [2, 4], [8, 9]], "coverage": 4, "gaps": [[1, 2], [4, 8]], "window": [0, 9]
}
assert run_case({"intervals": [], "window": [0, 5]})["gaps"] == [[0, 5]]
huge = 10 ** 500
assert run_case({"intervals": [[huge, huge + 2]]})["coverage"] == 2
assert "two finite endpoints" in run_case({"intervals": [None, [1, 2]]}, error=True)
print("Review regression checks passed.")
