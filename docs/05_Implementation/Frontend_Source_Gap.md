# Frontend Source Handover Status

The original source archive lacked the static frontend. Commit `58bbea1` closed the file-presence gap on 5 December 2026.

- [Static frontend](../../frontend/index.html): self-contained source snapshot from the deployed website.
- [Streamlit dashboard](../../dashboard/app.py): separate dashboard implementation.
- [Nginx reference](../../deploy/nginx/customer-churn-demo.conf.template): template, not an independently verified export of the active server.

Public HTTPS health and prediction were checked successfully on 8 December 2026. Actual browser screenshots, responsiveness and live Nginx configuration still require verification.
