# AUTHORITATIVE PROJECT METADATA — FIELDS SHOULD BE CURRENT

name: FxRates
display_name: drydock FxRates Refit Test Uat Case
short_description: Drydock uat - FxRates_RefitTest is the short change-management test. It starts from a copy of a finished FxRates build, a currency rates service in Python with FastAPI and SQLite, and applies four changes at once: a specification edit, a change ticket, a plain-text request that names no owner, and a database index. One refit and one build must deliver all four. The kit then runs the 35 original FxRates checks plus a live check of each visible change, folds the ticket into its specification, and confirms that nothing is left to build. Run with drydock uat FxRates_RefitTest --original-run <FxRates run>. Source Repo: none, the kit is original.
stack: Python
version:
build_state:
build_sub_state:
last_analyzed:
last_planned:
last_built:
build_dir:
brand:
git_repo:
release_tag:
