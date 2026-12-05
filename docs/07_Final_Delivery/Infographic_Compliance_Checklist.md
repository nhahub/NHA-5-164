# Project Infographic - Official Guide Compliance Checklist

## Team confirmation

The team confirms that the infographic is already completed and complies with the official DEPI Info Graphic Template Guide. The confirmed track name is **AWS & ML Engineer**, and the Project Team Leader is **Ammar**. The actual artwork was not included in the SharePoint reference ZIP or this documentation package, so this document records the agreed requirements; it is not a claim that the assistant independently inspected the image. The remaining handover action is to commit the finished image to the approved GitHub repository.

## Mandatory content / identity

- [x] Official DEPI Track Name confirmed by the team: `AWS & ML Engineer`.
- [x] Team confirms the infographic header uses the official DEPI identity and confirmed track name.
- [x] Use the official DEPI logo at top-left if available; otherwise use a clean DEPI wordmark. The DEPI branding should take approximately 8% of slide height and remain minimal.

## Canvas and format

- [x] Exactly ONE presentation slide / ONE image.
- [x] Landscape 16:9 aspect ratio.
- [x] Preferred resolution 2560 x 1440; minimum 1920 x 1080.
- [x] It is not a poster, portrait/vertical layout, long infographic, scrolling design, or multi-page document.
- [x] Usable in PowerPoint / Google Slides / Keynote without redesign.

## Information rules

- [x] Read and summarize the complete project documentation.
- [x] Include only information explicitly supported by the project documents; do not invent technologies, architecture layers, services, databases, or results.
- [x] Include applicable items only: project title, one-sentence summary, business problem, proposed solution, target users, core features, system components, technical architecture, AI components, tech stack, external services, APIs, database status, deployment strategy, development phases, deliverables, and future enhancements. Omit unavailable sections.
- [x] Use a left-to-right roadmap / horizontal flow.
- [x] Use keywords, not paragraphs; 2-4 bullets maximum per roadmap section.
- [x] Each roadmap block has an icon, short title, and 2-4 keywords.
- [x] Show actual system architecture: Browser/User -> HTML/JavaScript Frontend -> Nginx -> FastAPI -> Random Forest Pipeline -> Prediction Result; AWS ECR/EC2 and CloudWatch appear only where relevant to deployment/monitoring.
- [x] State database accurately: no separate customer SQL/NoSQL application database is used in the current implementation.
- [x] Display only technologies verified in the repository/deployment.
- [x] AI component should be described as churn prediction/classification using the Random Forest pipeline, not LLMs, RAG, agents, or neural networks.
- [x] Timeline uses project phases supported by the DEPI plan and completed project record.
- [x] Outcomes show only real deliverables (source code, deployed web app, API, model artifact, monitoring, documentation, presentation, and infographic as applicable).

## Visual style

- [x] Executive, minimal, elegant, engineering / corporate look.
- [x] Palette follows guide: deep blue, purple, cyan, orange highlight, green success, white/light-gray background.
- [x] Clear hierarchy, strong contrast, modern typography, readable labels, clean grid, balanced spacing.
- [x] Use icons, connected roadmap blocks, arrows or workflow connectors. Avoid clutter.

## Project-specific fact-checks

- [x] Project title: `Customer Churn Prediction & MLOps on AWS`.
- [x] Dataset: IBM Telco Customer Churn sample; 7,043 raw records; 21 raw columns.
- [x] Model: Random Forest pipeline; selected threshold about 0.3291.
- [x] Backend/API: FastAPI.
- [x] Frontend: HTML/CSS/JavaScript.
- [x] Deployment: Docker, Amazon ECR, Amazon EC2, Nginx, DuckDNS, Let's Encrypt HTTPS.
- [x] Monitoring: Amazon CloudWatch logs, metric filters, dashboard, and alarms.
- [x] Do not show an application database, Kubernetes, CI/CD, model retraining, authentication, an LLM, or an unimplemented feature as if it were deployed.
- [x] Do not label the model score as a calibrated churn probability.

## File to add to GitHub

The team confirms the final infographic file is ready. Commit the finished infographic as one image file (PNG preferred) in `docs/07_Final_Delivery/` or a clearly named `assets/` folder, and reference it from the root README and final submission checklist. Include the editable source slide if available.
