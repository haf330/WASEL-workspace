# WASEL proposal preparation

Prepared on 3 October 2026 for the accepted WASEL project direction.

## Instructions check

The six-page local course announcement (`https:lms.aub.edu.lb:pluginfile.php:3642359:mod_resource:content:4:503N_798S.pdf`) specifies Path A proposal content, a poster pitch, and final deliverables. It does not state an idea-PDF submission deadline, a deadline of 3 October 2026, or a separately required idea PDF. The PDF was prepared for today's submission as requested by the team. Course code in the new report is EECE 503P / 798S, following the user's correction rather than the older code in the announcement. The original announcement was not modified.

## Design and branding provenance

- Logo: the public [AUB Sites homepage](https://sites.aub.edu.lb/) supplies the [AUB horizontal logo](https://sites.aub.edu.lb/files/2022/09/AUB_Main_Horizontal_RGB-01.png), saved unchanged as `assets/aub_logo.png`.
- Academic formatting reference: [AUB University Libraries Thesis Guidelines](https://www.aub.edu.lb/Libraries/Documents/ThesisManual/thesis-manual.pdf), September 2022. Adapted university/title/author/date identification and readable Times New Roman body typography for a short course proposal. This document does not claim to meet the full thesis-deposit format.
- The [official AUB branded downloads page](https://www.aub.edu.lb/communications/logo/Pages/AUB_Official_Copies.aspx) redirected to sign-in. No authentication was attempted. The proposal uses a custom layout; it is not represented as an official downloaded template.

## Content basis

The report follows the current README, functional model, design brief, agent design, memory design and evaluation plan. It retains one operations agent, durable case coordination, warehouse-mediated collection and delivery, batch-to-order links, policy-validated routine autonomy, evidence-qualified milestones and human exception handling. Implementation, evaluation and operator validation are planned rather than reported as completed.

## Rebuild

Run `scripts/build_wasel_proposal.py` with a Python runtime containing ReportLab. The builder uses the macOS supplemental Arial and Times New Roman fonts and writes `output/pdf/wasel_project_proposal.pdf`.
