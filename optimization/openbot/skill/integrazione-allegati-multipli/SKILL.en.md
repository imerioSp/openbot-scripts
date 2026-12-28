---
name: Multiple attachment ingestion
description: "Integrate multiple attachments (JSON, JSONL, CSV) into a database or dataset in a single turn, one file at a time with checkpoints: validate, compare duplicates, save records and report the counts per file. Use it when several files arrive to be merged or when a long turn with many attachments may fail halfway."
---

# Multiple attachment ingestion

## Expected outcome

All valid attachments are ingested with zero duplicates, and a broken file or an interrupted turn does not lose the work already done nor force the user to resend the files.

## Procedure

1. **Inventory.** List each attachment with name, size and expected record count. If a file is unreadable or truncated, report it and proceed with the others.
2. **One file at a time.** Validate the structure before touching the database: parsing succeeded, required fields present, consistent types. An invalid file is skipped with the reason, it does not block the others.
3. **Deduplication key.** Decide the key before inserting (external id, URL, name+city, record hash) and compare each record both against the database and against what you have already inserted in this turn.
4. **Checkpoint.** After each file, save a small state to disk: file processed, records inserted and skipped, timestamp. If the turn dies, the retry resumes from there without duplicating.
5. **Batch insertion, one transaction per file.** All of the file or nothing: do not leave a file half ingested.
6. **Final verification.** Count the records in the database before and after and compare with the checkpoint. Report for each file: read, valid, inserted, duplicates skipped, errors.

## Constraints

- After a partial error, do not ask the user to resend the files: resume from the checkpoint.
- Do not trust the declared counts: count the real records.
- A duplicate is skipped, not updated, unless the user has requested a merge.
- Do not paste entire attachments in the report: only counts and a few examples.
- If an attachment contains personal data, do not copy them into the checkpoint or the report.

## Verification

- Database: total records = initial records + inserted, and no duplicate on the key.
- For each file there is a checkpoint marked completed, or the reason for discarding it.
- The report contains the five counts per file.
