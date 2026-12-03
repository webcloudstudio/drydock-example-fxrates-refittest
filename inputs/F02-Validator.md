# Read-only CSV validator

Add `./fxrates validate <csv>` to the existing command line. This belongs to FEATURE-Load.md:
it reuses the complete ECB CSV validation rules of load, without invoking the writing loader.
The command checks every row before reporting success. It never opens, initializes, creates or
changes the configured database, including on failure. All existing load/init/serve commands
and HTTP endpoints retain their behavior, including the history limit added by F01.

Valid input returns exit 0 and exactly `dates,rates\n<dates>,<rates>\n`, counting dates with
at least one rate and non-N/A rates, just as load does. Invalid CSV returns exit 3, empty stdout
and a nonempty stderr diagnostic identifying the offending one-based physical CSV row.
A missing input file returns exit 1 and empty stdout. Missing required arguments return exit 2.
Use existing validation rules for bad dates, invalid/zero/negative rates and malformed rows.
For a header plus rows `2025-01-02,2,150`, `2025-01-03,4,160`, `2025-01-06,6,180`
under `Date,USD,JPY`, successful stdout is exactly `dates,rates\n3,6\n`.

Provide executable acceptance criteria for valid input, an invalid later row, a missing file,
usage, unchanged populated-store bytes and no creation of a nonexistent configured database.
Use isolated temporary files. No new persistence operation or schema change is required.
