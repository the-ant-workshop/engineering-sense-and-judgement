# Proposal: incremental reporting sync every 5 minutes

Today `jobs/nightly_export.py` copies the whole `customers` table to the reporting database once a night. Sales would like fresher numbers during the day.

Proposal: replace the nightly job with an incremental sync every 5 minutes that copies the rows whose `updated_at` is later than the previous run.

Why it's safe: every change to a customer updates `updated_at`, so nothing is missed, and the incremental query is much cheaper than a full copy.
