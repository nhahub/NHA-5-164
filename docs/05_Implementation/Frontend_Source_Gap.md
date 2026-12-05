# Frontend Source Gap - Required Before Full Reproducible Handover

The live web interface was deployed on EC2 and confirmed working by the project team. However, the clean source handoff archive inspected for this repository did not contain the actual static frontend HTML/CSS/JavaScript files. It also did not contain the exact live Nginx server block.

Before declaring the repository fully reproducible, add the real deployed frontend files (the team's local `dashboard/` or `frontend/` source, if that is the version used on EC2) into a clearly named repository directory such as `frontend/`. Do not add only a screenshot: include the source HTML, CSS, JavaScript, and any local assets required by the page. Add a sanitized Nginx config after comparing it with the active EC2 configuration.

The checked-in Nginx file in `deploy/nginx/` is a reference template based on the recorded topology, not proof that it is identical to the active instance configuration.
