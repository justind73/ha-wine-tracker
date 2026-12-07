# Number 9 navigation candidate — 7 December 2026

Source baseline: accepted fork main `18bb522` (family access release
`1.11.0-api.7`). Candidate build: `1.11.0-api.8` on
`codex/smart-home-navigation-2026-12-07`. Prepared only; no live update, rebuild,
restart, options change or inventory operation was performed.

The cellar, Timeline, Statistics and retained chat template share one compact
heading include. In ingress, its return link targets `/dashboard-number-9/home`
in `_top`, without an ingress prefix or history-based navigation. Standalone
pages retain the heading without advertising an absent Home Assistant parent.
The app's own navigation/filters/settings remain intact. The chat layout reserves
its existing tab-bar/keyboard space while accommodating the new heading.

## Production comparison

Read-only Supervisor inventory verified app `64183197_wine_tracker` started on
`1.11.0-api.7`, authenticated ingress enabled, no exposed host port and
`panel_admin: false` in source. Live cellar, Timeline and Statistics returned their
existing headers without an H1; `/chat` redirects to the cellar because AI is
disabled. This release preserves that behavior and changes the retained chat page
only for installations where it is enabled.

The entire live stylesheet was read in bounded chunks to avoid the connector's
50KB truncation. Its LF-normalized bytes matched accepted source exactly:
SHA-256 `6e7a1d32829fb0f3f56a29009f24af02d33086bd763c44dbb61054d7de64ff48`.
Rendered headers and source were inspected before editing; no relevant UI drift
was found. This is not a claim that the app container's entire source tree was hashed.

Chrome DevTools inspection of the actual Home Assistant host confirmed a
same-origin iframe titled Wine Tracker without a `sandbox` attribute. The return
anchor's parent navigation is supported by that host. No live page code was modified
to inject a test link. DevTools was closed after inspection.

## Validation and remaining release work

Complete application suite: **608 passed, 1 skipped**. Focused Flask
route/auth/navigation tests: **160 passed**. New cases cover all four
pages, a signed-in family user via the trusted ingress peer, explicit parent route,
single H1, retained internal links, rejection of an untrusted direct peer,
standalone behavior and disabled-AI redirect.

An isolated Chromium fixture passed all four views at **1440, 390 and 320px**:
correct 24/16px gutter, at least 44px return target, one H1, no horizontal overflow,
chat composer clearance, and successful top-level navigation from each view.
Synthetic fixture HTML/data and screenshots are outside Git under
`smart-home-evidence-2026-12-07/wine-navigation`. External font requests were blocked
in the fixture; this verifies layout/navigation, not third-party icon delivery.

Independent review of runtime revision
`5db6b870602e8ad9f6f7353e2de3a6c3161877e8` found no actionable issues and
independently reran all six navigation cases successfully. The ordinary PR CI,
deployment and physical Companion-client acceptance remain separate gates.
After an authorised app update/rebuild,
verify the loaded fork build, home return from cellar and a secondary page on a
phone/Companion client, existing non-admin access, and unchanged inventory/options.
An app rebuild/restart is distinct from a Home Assistant Core restart; this frontend
change does not require restarting Core or changing Home Connect.

Rollback is the accepted `1.11.0-api.7` app source. Before an authorised update, keep
the normal complete `/share/wine-tracker` data backup and app/options recovery as
documented in `PRODUCTION.md`; do not replace or reset inventory to roll back this
source-only navigation change. The dedicated checkout and validation evidence are
retained until review, release acceptance and main reconciliation.
