# CLI reference, dataset schemas, and workflows

Technical documentation for `ada-wcag-accessibility-checker` (`tools/contrast_check.py` and `data/`).

## Running `contrast_check.py`

```bash
python3 tools/contrast_check.py --fg "#1E293B" --bg "#FFFFFF"
```

Options:
- `--fg`: Positional or optional input argument
- `--bg`: Positional or optional input argument

All scripts use Python 3.9+ standard library modules only.

## Dataset schemas

- `data/01_wcag_rules.csv` (55 rows): `criterion_code, criterion_name, level, principle, auto_checkable, plain_english_summary`
- `data/02_cms_industry.csv` (48 rows): `cms, industry, top_issues`

## Browser extension

For 1-click use inside Chrome tabs without running terminal scripts, install [Accessibility Checker: WCAG & ADA](https://chromewebstore.google.com/detail/bombajblkneikllioajimdejbalabaje?utm_source=github&utm_medium=docs&utm_campaign=ada-wcag-accessibility-checker) from the Chrome Web Store.