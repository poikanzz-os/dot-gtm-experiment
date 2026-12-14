# Buyer and signal research

Checked 2026-12-14. The comparison screened five organizations per option across employer and editorial discovery routes, followed by separate demand queries. This was buyer calibration. The [campaign run log](../run/run-log.md) records the later O1 cohort and its own denominator.

## Dot's product and the role

Dot offers self-service analytics in Slack, Teams, email and its app, with answers that show their sources and underlying queries. Its published integrations include Snowflake, BigQuery, dbt and LookML. This experiment assumes an available supported warehouse, documented metrics and a data team able to review definitions, correctness and access. Dot's YC posting says agency outbound fell short and describes an in-house role spanning channel experiments, sourcing and outreach agents, tooling and onboarding. Dot's buyer mix, close rates, distribution performance, deal sizes and budget process remain unknown. [Product](https://www.getdot.ai/) · [Integrations](https://www.getdot.ai/integrations) · [YC role](https://www.ycombinator.com/companies/getdot/jobs/whXAEQ7-founding-gtm-engineer-ex-founders-only-remote)

| Dot case | Previous workflow → reported use | Champion and potential economic sponsor | Limit |
|---|---|---|---|
| [Choco](https://www.getdot.ai/impact/choco), food ordering software | Routine answers were difficult to find across Looker dashboards → operational users asked for governed answers over Looker and Databricks. | Analytics Manager champion. Data or Analytics leadership is a plausible sponsor. | Dot reports annual time savings and estimated ROI. The case does not identify the sign-off. |
| [Duolingo](https://www.getdot.ai/impact/duolingo), language-learning software | Non-SQL users often needed the data teams → governed Slack answers with reviewable SQL. | Senior Software Engineer champion. Data Platform or Engineering leadership is a plausible sponsor. | Dot's estimate of annual hours saved comes from the customer case. |
| [Emerge](https://www.getdot.ai/impact/emerge), freight procurement | Conflicting dashboards and ad hoc inquiries → shared definitions and Slack answers. | Director of Software Engineering is the named champion and a plausible sponsor. | The case describes changes to data definitions alongside the assistant, with no isolated estimate of the assistant's effect. |
| [KRY](https://www.getdot.ai/impact/kry), digital health | Each conversion hypothesis needed manual analysis → Dot used existing LookML and documented definitions to explore a funnel. | Data and Analytics Lead is the practitioner and a plausible sponsor. | Dot describes a sized revenue opportunity. Realized revenue remains unverified. |

## 1. O1 · Governed self-service rollout

**Company and buyer.** UK/EU B2B software or fintech platforms with Snowflake or BigQuery and modeled metrics. The Head of Data or Analytics owns employee self-service. An analytics engineer or senior analyst may champion it, with platform or security approving access. Buying authority needs separate confirmation. Customer-facing embedded BI is outside this workflow.

**Trigger and offer.** A live hire or an attributable ongoing rollout with an explicit mandate for business users to answer recurring questions from governed data. Use a 90-day window for dated events. Offer a three-question workflow check against the official metric, source and expected answer. Choco shows a comparable operational workflow.

**Discovery.** Employer route used `"self-service analytics" "analytics engineer" careers dbt Snowflake 2026` and `"ad hoc reporting" "senior analytics" careers 2026 dbt`. Editorial route used `"self-service reporting" "data team" engineering blog 2026 warehouse` and `"reporting requests" "analytics team" engineering blog self service 2026`. A targeted ATS search using `"self-serve analytics" "report to" "dbt" SaaS Europe 2026` surfaced Pleo.

- **Pleo.** The open Staff Analytics Engineer description named semantic-layer selection and self-service work. A separate engineering article documents the modeled data platform. The selection concerns the semantic layer. Analytics-assistant purchase intent and the budget signer remain unknown. [Vacancy](https://jobs.ashbyhq.com/pleo/f7088170-f17d-4eb1-b6e8-cb947d2bb769) · [Engineering write-up](https://eng.pleo.io/building-for-the-next-level-of-growth-the-new-pleo-analytics-warehouse-faeadf0d55b6)
- **360Learning.** Its open analytics engineering role calls for trusted KPIs and self-service using Snowflake MCP. The company engineering guide describes Data's self-service mandate. This is an investment signal. The data owner, available channel and compatibility of a complementary workflow need checking at cohort stage. [Vacancy](https://jobs.lever.co/360learning/1ea40e82-5e2c-4b83-8f20-bbcddf62640d) · [Engineering guide](https://360learning.atlassian.net/wiki/spaces/EXTERNALKB/pages/248022306/Engineering+Team+Presentation)

**Reach.** Start with LinkedIn when the current functional owner and a professional path check out. The 360Learning guide supplies engineering leadership routes, with owner remit requiring its own check. Pleo's general contact form gives little evidence of routing to Data. Confirm work email before using it as a backup. A Snowflake partnership or data practitioner event provides a possible introduction, with access unconfirmed. [Pleo contact](https://www.pleo.io/en/contact) · [360Learning–Snowflake partnership](https://360learning.com/partner-marketplace/snowflake/)

**Yield.** Three live investments across five reviews, including Lovable where an existing agent leaves the coverage gap unresolved. Paddle's old original no longer verified a live hire and Workhuman's example covered external embedded BI. Zero verified open evaluations for an analytics assistant. [Lovable vacancy](https://lovable.dev/careers/analytics-engineer-69c3e9) · [Paddle board](https://jobs.ashbyhq.com/paddle) · [Workhuman implementation](https://aws.amazon.com/blogs/machine-learning/how-workhuman-built-multi-tenant-self-service-reporting-using-amazon-quick-sight-embedded-dashboards/)

## 2. O2 · BI migration or dashboard consolidation

**Company and buyer.** UK/EU private-sector organizations with a Head of BI or Director of Data Platform owning a named cutover to a supported warehouse with governed metrics. A migration lead can champion a test. Confirm who owns ongoing access before approaching.

**Trigger and offer.** An open project or a cutover announcement within 90 days with a live reporting gap. Offer to check one high-use KPI before and after cutover. Emerge describes a relevant workflow for reconciling conflicting definitions.

**Discovery.** Official route used `"BI migration" "Tableau" company careers 2026` and `"dashboard consolidation" "data platform" company 2026 careers`. Editorial route used `"migrating from Tableau" "analytics" engineering company 2026` and `"self-service" "dashboard migration" engineering blog 2026 company`.

- **cellcentric.** The partner implementation report documents a completed Tableau-to-Databricks AI/BI migration. A practitioner is identifiable, but the ongoing work described is adoption. Partner introduction access is unconfirmed. [Implementation report](https://www.databricks.com/blog/cellcentric-gets-more-teams-building-dashboards-databricks-aibi)
- **Barts Health.** The original advert documents a Qlik-to-Fabric/Power BI programme. The role closed on October 27 and the organization is outside the private-sector hypothesis. [Original advert](https://apps.trac.jobs/job-advert/8360656?ShowJobAdvert=&feedid=9002&set-locale=en-gb) · [Data team](https://data.bartshealth.nhs.uk/About/Meet-the-Team/)

**Reach and yield.** LinkedIn could work once the owner is verified. Published general email had no owner routing. Databricks is a possible introduction to cellcentric. Five reviewed, two named migrations and zero clearing timing and scope. [cellcentric contact](https://www.cellcentric.net/en-us/contact)

## 3. O3 · Internal analytics assistant

**Company and buyer.** US B2B software companies with a warehouse-backed assistant and a CTO or VP Data as potential sponsor. The Head of Data is the likely functional owner and the builder is a technical champion.

**Trigger and offer.** A live pilot or a report within 90 days naming a gap the team wants to address. Offer a five-question benchmark for correctness, permissions and escalation. Duolingo is the relevant governed Slack workflow example.

**Discovery.** Engineering route used `"internal data assistant" "engineering" company blog 2026` and `"text-to-SQL" "we built" engineering 2026 company`. Practitioner/employer route used `"natural language analytics" "data platform" careers OR conference 2026` and `"analytics agent" "data team" careers OR conference 2026`.

- **Customer.io.** Its Data and Analytics team reported earlier trials followed by an in-house Snowflake-backed assistant. Uncovered questions come back to the data team. Public evidence does not establish an active outside review. [Engineering article](https://customer.io/learn/how-we-work/agentic-data-analytics-smarty)
- **Clay.** It described a production assistant in Slack over modeled Snowflake data. A practitioner event discussed tooling, and the public material shows commitment to the build. [Engineering article](https://www.clay.com/blog/building-everyones-personal-data-scientist) · [Practitioner event](https://luma.com/8186tfjg)

**Reach and yield.** Both organizations identify the functional leads and a LinkedIn path was visible. Published email routes were generic. The practitioner event supplies a possible introduction with access unconfirmed. Five reviewed, two current builds and zero with an actionable outside evaluation or public request for help. [Customer.io contact](https://customer.io/contact)

## Direct-demand scan and ranking

For each workflow (self-service analytics, BI migration, natural-language analytics) search `"WORKFLOW" ("request for proposal" OR "vendor evaluation" OR "looking for a tool") 2026`. Search alternatives using `"WORKFLOW" ("alternative to" OR "replacing" OR "switching from") 2026 company`, including Tableau migration and analytics agent variants. Reopen originals with the company name. Zero verified open evaluations for a Dot-like assistant across the three options. One attributable BI tender had closed and was outside the selected segment. [BI tender](https://www.bnm.gov.my/procurement/procurement-notices/request-for-proposal-rfp-for-business-intelligence-bi-platform/)

Ranking **O1 → O3 → O2**. O1 had the best combination of product fit, current investment and plausible owner access. O3 had recent work and accessible technical owners, with commitments to internal builds. O2 had the weakest current timing.

## Selection · 2026-12-14

Andrejs approved O1 for one LinkedIn-first dry run. Target UK/EU B2B software and fintech platforms using modeled metrics on Snowflake or BigQuery. Require a current self-service Head of Data or Analytics (or verified functional equivalent) and an explicit live hire or attributable current rollout. Offer the three-question governed workflow check. The approved target is ten qualified accounts within thirty distinct company reviews. [Campaign DOT-01](../campaign/brief.md)

## Follow-up · Apify-assisted draft review

Andrejs asked to simplify the evidence threshold and use Apify B2 or B3. The draft shortlist now requires a live signal, the actual data environment and a current relevant leader or engineering sponsor. Exact rollout ownership can be qualified in the conversation. Apify B3 resolved current Data or Analytics contacts at Pleo, 360Learning and Accurx. The earlier evidence and outcomes remain in the run log.
