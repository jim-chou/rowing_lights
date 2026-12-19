# Outside reviews

How to start a review by another AI model and what to do with the result (part of `AGENTS.md` until 2026-12-16). Paths are from the repository's root.

## How much to review

- **Scripts first.** `common/fab/fab_check.py` compares each board's `bom.csv`, `cpl.csv` (rotations too) and gerbers with its board and netlist; ERC, DRC, `variant_check.py` and `report_check.py` do the rest. `review_brief.py` runs `fab_check.py`, ERC and DRC and gives the reviewer the results, so no model spends tokens on them. A difference that is meant goes in `fab/jlcpcb/fab_check.json` with its reason. When a review finds a kind of mistake a script could have caught, add it to the script.
- **Changes only, by default.** `review_brief.py <design> --since last` limits the review to what changed since that reviewer's newest review, and stops when nothing did. If that review covered one board only, give an older commit for the others. Make a full review (no `--since`) for a design's first one, after a redesign, and before an order.
- **One reviewer at a time.** A second model on the same files is for a full review before an order, or a finding in dispute. Use `--focus` to point it at what the first one could not check.

## Steps

When another AI model has reviewed the repository:

1. Review one design at a time (user, 2026-12-14). The review goes in that design's folder, `designs/<design>/review/<reviewer>_review.md`, never in `common/` or at the top level, with finding numbers that carry on across all designs (AG for Antigravity, FR for Fable; the next free number is in `common/<reviewer>_review.md`). A review of a variant (a build or a board variant) goes in its main design's file. `README.md`, "Outside reviews", has the format. Ask for the model and effort level to be written in it.
   **Keep the review files small (user, 2026-12-15).** Before adding a review, run `python common/rotate_reviews.py --apply`: the newest review stays in `<reviewer>_review.md` and `_response.md`, older ones move to `review/archive/<file>_<date>-<name>.md`, links are rewritten, and `<reviewer>_findings_index.md` (one line per finding: id, title, verdict) is regenerated. Never read the archive whole; give a reviewer the index to avoid repeating findings, not the history. To start an outside review, `python common/review_brief.py <design> --out <folder outside the repository> [--since <commit>]` writes a short `brief.md` (rules, key figures, ERC/DRC counts, open rows, report format, the first free finding number) and an `evidence/` folder, and prints the `agy_run.py` command; it replaces writing the prompt by hand. Run it from the main checkout after merging, so the reviewer sees the merged files. After adding the new review and its response, run the script again so the previous one moves out and the index gains the new rows. The index and archive files are generated or moved text: never edit them by hand, except a verdict in a response, which you change in its archive file and then regenerate the index.
2. Check every finding and write the verdicts in `designs/<design>/review/<reviewer>_review_response.md`. Add a row for the review to both indexes, `common/<reviewer>_review.md` and `common/<reviewer>_review_response.md`, and raise the next free number there. The indexes hold links only.
3. Update the rows in the review summaries with `report/records.py`.
4. Update **"How each AI model did on reviews"** in `common/SharedReviewSummary.md`: a row of counts and a note on the model. The counting rules are there. The user wants this kept up to date after every review.
5. Run `python report/review_summary.py --changed` and commit the PDFs with the Markdown. It rebuilds `common/Shared Review Summary.pdf`, which the main report links to above its contents (`report/front.md`): keep that file name and the heading "How each AI model did on reviews", or fix the links.
