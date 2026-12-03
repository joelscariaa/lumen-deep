# Security Policy

Lumen Deep is a static, single-file web game with no server, no accounts and no data collection. It stores only settings and best scores in the browser's `localStorage`.

## Reporting a vulnerability
Please **do not** open a public issue. Use GitHub's **Report a vulnerability** (Security tab, private vulnerability reporting) or email **YOUR-CONTACT-EMAIL**. We aim to reply within 7 days.

## Scope
In scope: cross-site scripting in the page, unsafe handling of query parameters (`?fast`, `?ts`), anything that could make the device vibrate or play sound in a harmful way, supply-chain risk in the Pages workflow.
Out of scope: issues in third-party browsers, or in Google Fonts.

## Supported versions
Only the latest release on `main`.
