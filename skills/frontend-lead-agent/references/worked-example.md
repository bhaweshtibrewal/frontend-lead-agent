# Worked example (invented)

A 30-person software company adds a billing page to its app and a pricing section to its marketing site. Every name
and number below is invented.

## 1. Intake

Goal: "Customers can see their plan and download invoices." Design source: the approved billing mock. Touches: app
screens, one new table primitive, the marketing pricing section. Open question for the owner: show yearly prices or
not (not guessed).

## 2. Cards

| Card | Owner | Write list | Done when |
|---|---|---|---|
| FE-11 | UI Engineer Agent | table primitive and its tokens | primitive passes keyboard and contrast checks |
| FE-12 | App Frontend Engineer Agent | billing route files | plan and invoices render from the real API at both widths |
| FE-13 | Website Frontend Engineer Agent | pricing section | matches the mock, waits on the owner's yearly price answer |

FE-11 lands first. All three cards pass `card_lint.py` with 0 findings.

## 3. Review of FE-12

The filled verdict in `review-checklist.md` is this review: two findings, bundle grew past the 200 KB budget because of
a date library. Verdict: approve with fixes.

## 4. Parity review of FE-13

Side-by-side page at both widths. The Design QA Reviewer Agent flags one stock gradient behind the price cards that is
not in the mock. Finding added. The builder fixes it and the page matches.

## 5. Hand back

Three cards planned, two reviewed, one waits on the owner's yearly price answer.
