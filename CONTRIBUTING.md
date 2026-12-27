# Contributing to ada-wcag-accessibility-checker

Pull requests and issue reports that add missing entries or fix outdated details are welcome.

1. Keep `data/*.csv` column headers intact.
2. Keep `tools/` scripts standard-library Python 3.9+ only.
3. Verify locally before opening a PR:

```bash
python3 tools/contrast_check.py --fg "#1E293B" --bg "#FFFFFF"
```