<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/dark/hero.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/light/hero.svg">
    <img src="assets/hero.svg" width="100%" alt="Rishabh Kothari. Mechatronics engineer building verifiable AI agents, ML & data systems.">
  </picture>
</p>

<p align="center">
  <a href="https://rishabh-kothari-tech.github.io/"><img src="assets/btn-portfolio.svg" height="41" alt="Portfolio"></a>&nbsp;
  <a href="https://www.linkedin.com/in/kothari-rishabhh/"><img src="assets/btn-linkedin.svg" height="41" alt="LinkedIn"></a>&nbsp;
  <a href="mailto:rishabhkothari898@gmail.com"><img src="assets/btn-email.svg" height="41" alt="Email me"></a>
</p>

I build software where errors carry real operational cost — robot fleets checking shelves before a pick, regulatory RAG citing the exact page, and leakage-safe models deciding which customers to call. Trained in mechatronics and EV R&D before AI/ML at IIT Gandhinagar, I publish the measurements alongside the bugs and limits.

## Selected engineering work

<a href="https://github.com/Rishabh-Kothari-tech/warehouse-amr-ros2"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/dark/warehouse-amr.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/light/warehouse-amr.svg">
    <img src="assets/warehouse-amr.svg" width="100%" alt="Warehouse AMR Fleet. Three-robot autonomous fleet with on-device vision and verified LLM planning. mAP50 0.925 · 59–65% shorter routes">
  </picture></a>

**[Read the Warehouse AMR code](https://github.com/Rishabh-Kothari-tech/warehouse-amr-ros2)**. Turns plain-English orders into validated missions for three Webots robots using a 3B local model and exact branch-and-bound fleet allocation (2,187 assignments in 0.3 s). A YOLO11n ONNX detector trained on 3,000 synthetic renders catches stock-outs before picks. _Runs in 2.5 GB RAM on a laptop GTX 1650; evaluated in simulation, not yet on physical hardware._

<a href="https://github.com/Rishabh-Kothari-tech/sebi-regulatory-rag"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/dark/sebi-rag.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/light/sebi-rag.svg">
    <img src="assets/sebi-rag.svg" width="100%" alt="SEBI Regulatory RAG. Answers questions on India’s listing rules with page-offset citations. Recall@5 0.94 · 471 sub-reg chunks">
  </picture></a>

**[Read the SEBI RAG code](https://github.com/Rishabh-Kothari-tech/sebi-regulatory-rag)**. Combines BM25 and MiniLM dense search via Reciprocal Rank Fusion over the SEBI LODR Regulations PDF (471 sub-regulation chunks). Page numbers come from character offsets rather than text search, fixing 150 broken citations found during audits. _Eval set is 25 questions; superseded footnote text still leaks into some chunks and is documented openly._

<a href="https://github.com/Rishabh-Kothari-tech/marketlane-service-recovery"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/dark/marketlane.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/light/marketlane.svg">
    <img src="assets/marketlane.svg" width="100%" alt="MarketLane Service Recovery. Predicts next-month repeat orders so a 900-call team spends budget where it counts. ROC-AUC 0.654 vs 0.571 · +41% value">
  </picture></a>

**[Read the MarketLane study](https://github.com/Rishabh-Kothari-tech/marketlane-service-recovery)**. Builds a strictly chronological customer-month panel (79,470 rows from 10 tables) using only timestamps before day 1 of each month. Newton-method logistic regression covers INR 4.19 Cr of past sales vs INR 2.97 Cr for issue-only rules at the same call budget. _Predicts purchase likelihood, not call uplift — measuring causal lift needs a randomized hold-back._

<a href="https://github.com/Rishabh-Kothari-tech/shopping-sessions-rust"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/dark/shopping-rust.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/light/shopping-rust.svg">
    <img src="assets/shopping-rust.svg" width="100%" alt="Shopping Sessions Pipeline. Multi-threaded event sessioniser built for the Builders Buildathon Databricks track. 1M events in 0.736 s · 32 shards">
  </picture></a>

**[Read the Rust pipeline](https://github.com/Rishabh-Kothari-tech/shopping-sessions-rust)**. Memory-maps raw clickstream data with zero-copy slicing via memchr, custom mimalloc allocation, and 32 partitioned Rayon shards writing compressed Apache Arrow Parquet output inside Docker. _No README exists inside the repo yet — visitors currently land straight on Cargo.toml and src/main.rs._

<a href="https://github.com/Rishabh-Kothari-tech/job-monitor"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/dark/job-monitor.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/light/job-monitor.svg">
    <img src="assets/job-monitor.svg" width="100%" alt="AI/ML Job Monitor. Hybrid cloud + home-IP scraper scoring AI/ML roles and sending Telegram alerts. 5 sources · every 2h · score ≥ 70">
  </picture></a>

**[Read the job-monitor code](https://github.com/Rishabh-Kothari-tech/job-monitor)**. Polls Greenhouse, Lever, Ashby, Workday, Adzuna, LinkedIn and Indeed on GitHub Actions, then runs Playwright on a Windows PC for Naukri to bypass datacenter blocks. State syncs via an orphan SQLite branch so alerts never duplicate. _Built for personal job-search automation; notify-only and never auto-applies._

<a href="https://github.com/Rishabh-Kothari-tech/c2-build1-brief-C-group-10"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/dark/brief-c.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/light/brief-c.svg">
    <img src="assets/brief-c.svg" width="100%" alt="Invoice-to-Capture Reconciliation. Board-facing H1 2026 revenue bridge separating uncollected cash from timing lag. ₹26.828 Cr billed · ₹1.947 Cr open">
  </picture></a>

**[Read the reconciliation repo](https://github.com/Rishabh-Kothari-tech/c2-build1-brief-C-group-10)**. Audited H1 2026 invoices against payment captures for a diagnostics case study, isolating 5% actual volume growth against an 18% plan and tracing ₹1.947 Cr open balances plus 1,541 unmatched captures (₹26.68 L). _Row-level finance packs are git-ignored; repo ships reproducible notebooks and decision logs only._

<a href="https://github.com/Rishabh-Kothari-tech/steel-production-analysis"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/dark/steel-quality.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/light/steel-quality.svg">
    <img src="assets/steel-quality.svg" width="100%" alt="Steel Quality Prediction. Regression benchmark on industrial steel process telemetry from exchange semester. RF / SVR / MLP / GPR / LSTM">
  </picture></a>

**[Read the steel analysis](https://github.com/Rishabh-Kothari-tech/steel-production-analysis)**. Applied ML coursework (190.015) at Montanuniversität Leoben, Austria. Preprocessed ~11k normalized process records and benchmarked five model families with residual diagnostics and feature-importance plots. _Noisy industrial sensor data kept best R² around 0.42; report PDF and slides included._

## Patent & research

<picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/dark/research.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/light/research.svg">
    <img src="assets/research.svg" width="100%" alt="Indian Patent IN 202611122327 A (co-inventor), SDAF Springer CCIS (first author), STRAT-AI IJCACI 2026 (co-author).">
  </picture>

First-author paper on human-AI decision authority (**SDAF**, Springer CCIS) and co-inventor on **IN 202611122327 A** (governance-constrained AI strategy recommendations). Full citations and certificates on my [portfolio](https://rishabh-kothari-tech.github.io/).

## What I build with

<picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/dark/stack.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/light/stack.svg">
    <img src="assets/stack.svg" width="100%" alt="Robotics & Edge, Agents & RAG, ML & Evaluation, Systems & Data, Shipping & Web.">
  </picture>

## Activity grid

<img src="https://github.com/Rishabh-Kothari-tech/Rishabh-Kothari-tech/raw/output/lidar-grid.svg" width="100%" alt="Isometric warehouse rack grid drawn nightly from live GitHub contributions.">

<sub>Redrawn every night from live GitHub activity by <a href="scripts/lidar_grid.py">scripts/lidar_grid.py</a>.</sub>
