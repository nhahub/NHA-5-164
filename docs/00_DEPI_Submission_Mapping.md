# DEPI Final Submission Requirements - Project Mapping

This mapping was prepared against the supplied files:
- `Project DocumentationWith Info-Graph.pdf` (14 pages)
- `R5- Project Documentation Last Updates.pdf` (5 pages)
- `R5- Project Documentation .pdf` (5 pages)
- `R5- Projects_Instructions_Final - For Trainees .pdf` (3 pages)
- `Info Graphic Template Guide.pdf` (9 pages)
- `Proposal Template.docx`
- `Plan.png` (DEPI project lifecycle graphic)

The 14-page `Project DocumentationWith Info-Graph.pdf` is the supplied version that explicitly adds the project infographic under Final Presentation & Reports. The standalone 9-page guide defines the infographic as one presentation slide, landscape 16:9, not a poster or multi-page document.

**Project Team Leader:** Ammar Mobark (Deployment & Monitoring).  
**DEPI Track:** AWS & ML Engineer.  
**Presentation and infographic status:** The team confirms that both final assets are completed and comply with the supplied DEPI specifications. The actual files still need to be confirmed as committed to the scholarship repository.

## 1. Required final handover items

| Handover item | What must be present in the team repository | Current package status |
|---|---|---|
| Project source code | Full working source, data-preparation/model/API/frontend/deployment files, tests, and README | Existing team repository is linked; re-check all member deliverables and deployment files before sign-off. |
| Project presentation | Actual final PPT/PDF summarizing the problem, methods, architecture, results, challenges, and team contributions | Team confirms the final presentation is completed and complies with the DEPI requirements. Add the actual PPT/PDF file to the approved GitHub repository; the presentation file itself was not part of the SharePoint reference ZIP. |
| Project infographic | One single-slide infographic image following the official guide | Team confirms the final infographic is completed and complies with the official Info Graphic Template Guide. Add the actual single-slide image file to the approved GitHub repository; the image itself was not part of the SharePoint reference ZIP. |
| Project documentation | Planning, proposal, literature review/feedback record, requirements, design, implementation, testing, and final reports | This `docs/` package provides the written documentation; some evidence-dependent fields remain marked for verification. |

**All project documents are required to be uploaded to GitHub.** The infographic is explicitly included in the final-delivery list in the combined Project Documentation with Info-Graph file.

## 2. Project Planning & Management

| Official item | Package file(s) | Notes |
|---|---|---|
| Project Proposal | `01_Project_Planning/Project_Proposal_Filled.docx`, `Project_Proposal.md` | Word version follows the supplied proposal template and names Ammar as Project Team Leader; the DEPI track is AWS & ML Engineer. |
| Project Plan | `01_Project_Planning/Project_Plan.md` | Includes dates, milestones, resource allocation, and dependencies. |
| Timeline / Gantt chart | `01_Project_Planning/Project_Gantt.md` | Includes official date windows; DEPI course-week milestones are also recorded in Project Plan. |
| Task Assignment & Roles | `01_Project_Planning/Team_Roles.md`, Proposal | Team roles are recorded; Ammar is the named Project Team Leader and official representative. |
| Risk Assessment | `01_Project_Planning/Risk_Assessment.md` | Risk and mitigation register. |
| KPIs | `01_Project_Planning/KPIs.md` | Separates measured model results from proposed operational targets. |

## 3. Literature Review / Lecturer Review

| Official item | Package file(s) | Notes |
|---|---|---|
| Literature Review | `02_Literature_Review/Literature_Review.md` | Research context and relevance to churn prediction. |
| Feedback & Evaluation | `02_Literature_Review/Feedback_Evaluation.md` | Lecturer comments must be copied from real feedback; none were included in the reference ZIP. |
| Suggested Improvements | `02_Literature_Review/Feedback_Evaluation.md` | Clearly labelled as team-identified improvements, not lecturer feedback. |
| Final Grading Criteria | `02_Literature_Review/Feedback_Evaluation.md` | Official mark weights were not provided; insert the real rubric when received. |

The older R5 document labels this phase `Lecturer Review`; the updated Project Documentation Guidelines label it `Literature Review` while retaining feedback/evaluation, improvements, and grading-criteria items. Keep both lecturer feedback and the research review as separate pieces of evidence.

## 4. Requirements Gathering

| Official item | Package file(s) |
|---|---|
| Stakeholder Analysis | `03_Requirements/Stakeholder_Analysis.md` |
| User Stories & Use Cases | `03_Requirements/User_Stories_and_Use_Cases.md`, `04_System_Design/Diagrams/README.md` |
| Functional / Non-functional Requirements | `03_Requirements/Requirements_Specification.md` |

## 5. System Analysis & Design

| Official item | Package file(s) | Evidence note |
|---|---|---|
| Problem Statement & Objectives | `01_Project_Planning/Project_Proposal.md`, `07_Final_Delivery/Final_Report.md` |
| Use Case Diagram | `04_System_Design/Diagrams/README.md` | Mermaid source; confirm GitHub renders it. |
| Software Architecture | `04_System_Design/System_Architecture.md`, diagrams |
| ERD / Logical & Physical Schema | `04_System_Design/Data_Model_and_Schema.md` | No application database exists in the current build. Document the dataset schema and explain why a relational ERD is not applicable; do not invent tables. |
| Context & Level-1 DFD | `04_System_Design/Diagrams/README.md` |
| Sequence Diagram | Same |
| Activity Diagram | Same |
| State Diagram | Same |
| Class Diagram | Same | Conceptual only until reconciled with real source classes. |
| Wireframes & Mockups | `04_System_Design/UI_UX_Design.md` | Text wireframe is included; add actual interface screenshots/mockups if required by evaluator. |
| UI/UX Guidelines | Same |
| Technology Stack | `04_System_Design/System_Architecture.md` |
| Deployment Diagram | `04_System_Design/Diagrams/README.md` |
| Component Diagram | Same |
| API Documentation | `04_System_Design/API_Documentation.md` | Must match live OpenAPI schema. |
| Testing & Validation Plan | `06_Testing/` | Executed evidence must be added separately. |
| Deployment Strategy | `05_Implementation/Deployment_and_Execution_Guide.md` |

## 6. Implementation (Source Code & Execution)

| Official item | Package file(s) | Notes |
|---|---|---|
| Structured/source code | Project repository | The documentation ZIP does not replace the source-code repository. |
| Coding standards / modularity / error handling | `05_Implementation/Implementation_and_Coding_Standards.md` | Reconcile with actual source code. |
| Version control repository | `05_Implementation/Version_Control_and_Collaboration.md` | Current known repo URL: `https://github.com/nhahub/NHA-5-164`. |
| Branching / commit history | Same | Include current branch/commit screenshots or links. |
| CI/CD | Same | Only claim CI/CD if an actual workflow exists; currently not recorded as implemented. |
| README / Installation / Configuration / Execution | Root project `README.md` plus `05_Implementation/Deployment_and_Execution_Guide.md` | The root README must be checked and completed in the actual source repository. |
| Deployed application | `https://customer-churn-demo.duckdns.org` | Add a live link and sanitized screenshots. |

## 7. Testing & Quality Assurance

| Official item | Package file(s) | Notes |
|---|---|---|
| Test Plan | `06_Testing/Test_Plan.md` |
| Test Cases | `06_Testing/Test_Cases.md` | Record actual date, tester, result, and evidence for every executed case. |
| Automated Tests | Existing project `tests/` directory | List exact scripts and commands from the current source repository. |
| Bug Reports | `06_Testing/Bug_Reports.md` | One resolved frontend issue and open verification items are recorded. |

## 8. Final Presentation & Reports

| Official item | Package file(s) | Notes |
|---|---|---|
| User Manual | `07_Final_Delivery/User_Manual.md` |
| Technical Documentation | Architecture, data model, API, deployment, and final report files |
| Final Project Report | `07_Final_Delivery/Final_Report.md` |
| Project Presentation | Team's actual PPT/PDF | Must be copied into the repository; outline in this package is not the slide deck itself. |
| Video Demonstration | Optional |
| Project Infographic | Team's actual infographic image | Must be one 16:9 landscape slide image and comply with the separate guide. |

## 9. DEPI-specific instructions from the trainee guide

- Project groups must have 4-6 members unless an exception is approved. The recorded team has four members, which falls within the stated range.
- A Project Team Leader must be designated as the team's representative and submitter. The team confirms Ammar (Deployment & Monitoring) as Project Team Leader.
- The supplied guide says the company creates each project repository under the official Skills Dynamix organization account and says not to upload to a personal GitHub account. The known repository URL is under the `nhahub` owner. Verify in writing that this is the assigned Skills Dynamix organization repository; if it is not, request the correct organization repository/invitation before final handover.
- The final presentation is reported by the team as complete and compliant; it must show each member's completed work and responsibility. Commit the actual file to the approved repository.
- The supplied roadmap graphic identifies: Team Formation & Planning (Week 5), Instructor Review (Week 7), Requirements Gathering (Weeks 9-10), Analysis & Design (from Week 12), Implementation, Testing, and Release & Final Presentation (Week 21).

## 10. Critical sign-off items

The team confirms that the presentation and infographic are complete and comply with the supplied specifications. Do not mark the submission complete until the actual source-code repository, actual presentation file, actual infographic image, required written documents, approved GitHub organization, and test evidence have all been uploaded or checked. The Project Team Leader is Ammar.
