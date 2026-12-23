# Project guide for coding agents

## Overview
This repository contains the Acme Storefront web app (Next.js + TypeScript) and a small Node API.
Use 2 spaces for indentation, never tabs. Use single quotes in TypeScript files and double quotes in JSON.

Always run the full test suite with `npm run test` and the linter with `npm run lint` before you open a pull request, and never push directly to the main branch because branch protection will reject it anyway.

## Architecture
- Module `src/modules/feature_01` handles feature 1: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 1, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_02` handles feature 2: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 2, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_03` handles feature 3: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 3, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_04` handles feature 4: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 4, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_05` handles feature 5: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 5, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_06` handles feature 6: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 6, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_07` handles feature 7: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 7, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_08` handles feature 8: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 8, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_09` handles feature 9: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 9, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_10` handles feature 10: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 10, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_11` handles feature 11: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 11, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_12` handles feature 12: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 12, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_13` handles feature 13: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 13, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_14` handles feature 14: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 14, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_15` handles feature 15: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 15, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_16` handles feature 16: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 16, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_17` handles feature 17: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 17, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_18` handles feature 18: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 18, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_19` handles feature 19: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 19, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_20` handles feature 20: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 20, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_21` handles feature 21: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 21, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_22` handles feature 22: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 22, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_23` handles feature 23: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 23, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_24` handles feature 24: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 24, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_25` handles feature 25: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 25, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_26` handles feature 26: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 26, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_27` handles feature 27: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 27, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_28` handles feature 28: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 28, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_29` handles feature 29: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 29, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_30` handles feature 30: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 30, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_31` handles feature 31: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 31, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_32` handles feature 32: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 32, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_33` handles feature 33: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 33, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_34` handles feature 34: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 34, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_35` handles feature 35: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 35, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_36` handles feature 36: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 36, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_37` handles feature 37: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 37, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_38` handles feature 38: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 38, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_39` handles feature 39: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 39, update its README and regenerate the OpenAPI snapshot.
- Module `src/modules/feature_40` handles feature 40: it owns its routes, validation schemas, database queries, background jobs and unit tests. When you change feature 40, update its README and regenerate the OpenAPI snapshot.

## Coding conventions
1. Convention 1: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
2. Convention 2: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
3. Convention 3: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
4. Convention 4: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
5. Convention 5: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
6. Convention 6: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
7. Convention 7: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
8. Convention 8: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
9. Convention 9: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
10. Convention 10: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
11. Convention 11: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
12. Convention 12: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
13. Convention 13: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
14. Convention 14: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
15. Convention 15: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
16. Convention 16: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
17. Convention 17: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
18. Convention 18: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
19. Convention 19: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
20. Convention 20: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
21. Convention 21: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
22. Convention 22: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
23. Convention 23: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
24. Convention 24: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
25. Convention 25: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
26. Convention 26: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
27. Convention 27: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
28. Convention 28: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
29. Convention 29: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.
30. Convention 30: keep functions small, name booleans with is/has prefixes, prefer early returns, and add a short comment only when the intent is not obvious from the code itself. Avoid default exports except for pages.

## Commands
- Install: `npm ci`
- Dev server: `npm run dev`
- Tests: `npm run test`
- Lint: `npm run lint`

Always run the full test suite with `npm run test` and the linter with `npm run lint` before you open a pull request, and never push directly to the main branch because branch protection will reject it anyway.

## Debugging history (kept for reference)
- 2026-03-02: investigated flaky test in checkout flow, root cause was a race between cart hydration and price calculation; fixed by awaiting the cart store before computing totals. Do not reintroduce the old helper.
- 2026-03-19: investigated flaky test in checkout flow, root cause was a race between cart hydration and price calculation; fixed by awaiting the cart store before computing totals. Do not reintroduce the old helper.
- 2026-04-07: investigated flaky test in checkout flow, root cause was a race between cart hydration and price calculation; fixed by awaiting the cart store before computing totals. Do not reintroduce the old helper.
- 2026-04-25: investigated flaky test in checkout flow, root cause was a race between cart hydration and price calculation; fixed by awaiting the cart store before computing totals. Do not reintroduce the old helper.
- 2026-05-11: investigated flaky test in checkout flow, root cause was a race between cart hydration and price calculation; fixed by awaiting the cart store before computing totals. Do not reintroduce the old helper.
- 2026-05-30: investigated flaky test in checkout flow, root cause was a race between cart hydration and price calculation; fixed by awaiting the cart store before computing totals. Do not reintroduce the old helper.
- 2026-06-14: investigated flaky test in checkout flow, root cause was a race between cart hydration and price calculation; fixed by awaiting the cart store before computing totals. Do not reintroduce the old helper.
- 2026-07-01: investigated flaky test in checkout flow, root cause was a race between cart hydration and price calculation; fixed by awaiting the cart store before computing totals. Do not reintroduce the old helper.
- 2026-07-22: investigated flaky test in checkout flow, root cause was a race between cart hydration and price calculation; fixed by awaiting the cart store before computing totals. Do not reintroduce the old helper.
- 2026-08-09: investigated flaky test in checkout flow, root cause was a race between cart hydration and price calculation; fixed by awaiting the cart store before computing totals. Do not reintroduce the old helper.
- 2026-08-27: investigated flaky test in checkout flow, root cause was a race between cart hydration and price calculation; fixed by awaiting the cart store before computing totals. Do not reintroduce the old helper.
- 2026-09-15: investigated flaky test in checkout flow, root cause was a race between cart hydration and price calculation; fixed by awaiting the cart store before computing totals. Do not reintroduce the old helper.

## Secrets (DO NOT DO THIS)
Staging deploy key: sk-ant-api03-EXAMPLENOTREALKEY000000000000000000000000
