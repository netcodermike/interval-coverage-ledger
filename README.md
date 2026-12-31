# Interval Coverage Ledger

Merge overlapping numeric intervals and report total coverage and gaps.

![Sample run from Interval Coverage Ledger](docs/demo.webp)

## Interactive explorer

[Open the browser version](https://surfingcoder.com/apps/interval-coverage-ledger/) or open `index.html` directly from a local checkout. The page runs offline without a server. Slide a fixed window across the intervals to find uncovered time and see where entries overlap.

Use **Download input** to save the current example as JSON for the CLI. Open **Inspect results** for the numerical breakdown. The browser controls cover a bounded example. The command-line interface below supports the full input format.

![Coverage over time](docs/explorer.webp)

## Run

Install Python 3.11 or newer. Run these commands from the repository root.

```sh
python app.py sample.json
```

Replace `sample.json` with a JSON file following the same structure. The app prints a JSON report to standard output.

Use finite numbers and strictly increasing start and end endpoints. Intervals are treated as half-open and touching intervals are merged.

Optionally set `window` to two increasing endpoints, such as `[0, 9]`. Coverage is clipped to that window, with uncovered time at either boundary included in `gaps`.

## Verify

Run `python check.py` with Python 3.11 or newer after the build step when applicable. The check verifies the bundled scenario and exercises the additional inputs and edge cases.

After building the CLI as described above, run `node --test explorer.test.cjs` with Node.js 22 or newer to check the interactive model, edge case and exported inputs against the original program.
