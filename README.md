# tazura-csv-cleanup-kit

A practical CSV cleanup kit: checklist, validator, and examples for tidy, reliable data files.

## Why clean your CSVs?

Messy spreadsheets create silent errors: duplicate rows, inconsistent dates, stray spaces, mixed phone formats, and missing values. This kit gives you a repeatable pass you can run before importing data into a CRM, accounting tool, store, or database.

## Cleanup checklist

- [ ] Keep an untouched backup of the original file.
- [ ] Confirm one header row, with short, unique, lowercase column names.
- [ ] Remove fully blank rows and columns.
- [ ] Trim leading and trailing spaces in every cell.
- [ ] Standardize dates to YYYY-MM-DD.
- [ ] Standardize phone numbers and postal codes to one format.
- [ ] Normalize capitalization for names, cities, and categories.
- [ ] Find and resolve duplicate rows and duplicate IDs/emails.
- [ ] Fill or flag missing required values — never guess silently.
- [ ] Check numbers are numbers (no currency symbols or commas inside values).
- [ ] Validate email addresses and URLs.
- [ ] Confirm the delimiter and encoding (UTF-8) before import.
- [ ] Spot-check row counts before and after cleanup.

## Validator

Run the included validator (`validate_csv.py`) to flag duplicate rows, blank required fields, inconsistent column counts, and stray whitespace:

```bash
python3 validate_csv.py your-file.csv
```

## Examples

See `examples/messy.csv` for a typical messy export and `examples/clean.csv` for the cleaned result.

## Licence

MIT — see `LICENSE`.
