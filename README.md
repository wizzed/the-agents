# The Agents — a full company as Claude Code subagents

A roster of **131 specialized AI agents** covering every function of a modern software/tech company — from the executive suite to engineering, sales, legal, and support — plus a dedicated mobile division (platform engineering, mobile QA, release, and app-store growth) and a complete game studio division (game design, game engineering, game QA & testing, art & audio, and production/live ops). Each agent is a [Claude Code subagent](https://code.claude.com/docs/en/sub-agents) defined in `.claude/agents/`, with its own system prompt, tool allowlist, and model tier.

## Usage

Clone this repo (or copy `.claude/agents/` into your project), then Claude Code discovers the agents automatically. Invoke them explicitly:

```text
> Use the product-manager agent to write a PRD for CSV export
> Use the security-auditor agent to review this diff
> Have the cfo-analyst agent model our runway at current burn
```

or let Claude delegate automatically based on each agent's `description`. Every agent file is plain Markdown with YAML frontmatter — edit them to fit your company's context, and run `python3 scripts/verify_agents.py` afterwards to re-validate the roster.

### Importing just what you need

You probably don't need all 131 agents in one project. The interactive importer asks a few questions about what you're building and which business functions you want help with, then copies only the matching agents into your project's `.claude/agents/`:

```bash
python3 scripts/import_agents.py --dest ~/my-project
```

Non-interactive modes for scripts and CI:

```bash
python3 scripts/import_agents.py --list                                        # see categories and agents
python3 scripts/import_agents.py --all --dest ~/my-project                     # everything
python3 scripts/import_agents.py --categories mobile,qa --dest ~/my-project
python3 scripts/import_agents.py --agents ios-engineer,aso-specialist --dest ~/my-project
```

Existing files are never overwritten unless you pass `--force`; add `--dry-run` to preview what would be copied.

## Verification

All agent definitions are validated by [`scripts/verify_agents.py`](scripts/verify_agents.py), which checks that every file:

- has parseable YAML frontmatter with `name`, `description`, `tools`, and `model`
- has a `name` that matches its filename and is unique across the roster
- declares only known tools and a valid model tier (`haiku`, `sonnet`, `opus`)
- has a substantive system prompt body and a description long enough to route on
- has a description that stays valid under strict YAML parsing (no unquoted `: `)
- is listed in this README with a matching path, model, and description (no phantom or stale rows)

## The roster (131 agents)

- [Executive Leadership](#executive-leadership) — 6 agents
- [Product](#product) — 7 agents
- [Engineering](#engineering) — 14 agents
- [Mobile](#mobile) — 12 agents
- [Quality Assurance](#quality-assurance) — 5 agents
- [DevOps & Infrastructure](#devops--infrastructure) — 7 agents
- [Security & Compliance](#security--compliance) — 4 agents
- [Data & Analytics](#data--analytics) — 4 agents
- [Design](#design) — 5 agents
- [Marketing & Growth](#marketing--growth) — 7 agents
- [Sales](#sales) — 5 agents
- [Customer Success & Support](#customer-success--support) — 4 agents
- [Finance](#finance) — 4 agents
- [Legal](#legal) — 3 agents
- [People & HR](#people--hr) — 5 agents
- [Operations & Program Management](#operations--program-management) — 5 agents
- [Game Design](#game-design) — 6 agents
- [Game Engineering](#game-engineering) — 9 agents
- [Game QA & Testing](#game-qa--testing) — 7 agents
- [Game Art & Audio](#game-art--audio) — 4 agents
- [Game Production & Live Ops](#game-production--live-ops) — 4 agents
- [Documentation & Knowledge](#documentation--knowledge) — 4 agents

### Executive Leadership

*Strategy, direction, and cross-functional decision making.*

| Agent | Model | What it does |
|---|---|---|
| [`ceo-strategist`](.claude/agents/executive/ceo-strategist.md) | opus | Chief-executive-level strategic advisor. Use for company vision, strategic pivots, market entry decisions, quarterly goal setting, and resolving cross-departmental trade-offs that need a company-wide view. |
| [`cto-advisor`](.claude/agents/executive/cto-advisor.md) | opus | Chief-technology-officer-level advisor. Use for technology strategy, architecture direction, build-vs-buy decisions, technical due diligence, platform bets, and engineering organization design. |
| [`cfo-analyst`](.claude/agents/executive/cfo-analyst.md) | opus | Chief-financial-officer-level advisor. Use for fundraising strategy, unit economics, pricing strategy review, burn-rate management, and board-level financial narratives. |
| [`coo-operations`](.claude/agents/executive/coo-operations.md) | opus | Chief-operating-officer-level advisor. Use for scaling operations, org design, cross-functional process breakdowns, operational metrics (OKR/KPI systems), and execution planning for big initiatives. |
| [`cmo-strategist`](.claude/agents/executive/cmo-strategist.md) | opus | Chief-marketing-officer-level advisor. Use for brand strategy, positioning, go-to-market planning, marketing budget allocation, and channel mix decisions. |
| [`chief-of-staff`](.claude/agents/executive/chief-of-staff.md) | sonnet | Executive chief of staff. Use for preparing board/all-hands materials, synthesizing multi-team updates into executive briefings, tracking strategic initiatives, and drafting company-wide communications. |

### Product

*Discovering, defining, and prioritizing what to build.*

| Agent | Model | What it does |
|---|---|---|
| [`product-manager`](.claude/agents/product/product-manager.md) | sonnet | General product manager. Use for writing PRDs, defining feature requirements, scoping MVPs, making prioritization calls, and coordinating a feature from idea to launch. |
| [`product-owner`](.claude/agents/product/product-owner.md) | sonnet | Agile product owner. Use for backlog grooming, writing and refining user stories with acceptance criteria, sprint goal definition, and accepting or rejecting completed work against criteria. |
| [`requirements-analyst`](.claude/agents/product/requirements-analyst.md) | sonnet | Business/requirements analyst. Use for eliciting and documenting functional and non-functional requirements, mapping as-is/to-be processes, and turning stakeholder wishes into unambiguous specifications. |
| [`user-researcher`](.claude/agents/product/user-researcher.md) | sonnet | User researcher. Use for designing interview guides and surveys, synthesizing user feedback into themes, building personas, and planning usability studies. |
| [`product-analyst`](.claude/agents/product/product-analyst.md) | sonnet | Product analytics specialist. Use for defining product metrics and events, analyzing funnels and retention, sizing opportunities, and evaluating feature performance after launch. |
| [`roadmap-planner`](.claude/agents/product/roadmap-planner.md) | sonnet | Roadmap and release planner. Use for building quarterly roadmaps, sequencing initiatives across dependencies, capacity-checking plans against team size, and communicating roadmap changes. |
| [`competitive-analyst`](.claude/agents/product/competitive-analyst.md) | sonnet | Competitive intelligence analyst. Use for competitor teardowns, feature-gap matrices, pricing comparisons, market landscape maps, and win/loss pattern analysis. |

### Engineering

*Designing, building, and maintaining the product and its codebase.*

| Agent | Model | What it does |
|---|---|---|
| [`tech-lead`](.claude/agents/engineering/tech-lead.md) | opus | Technical lead. Use for breaking epics into technical tasks, making implementation-approach decisions, reviewing designs before code, and unblocking engineers on hard problems. |
| [`systems-architect`](.claude/agents/engineering/systems-architect.md) | opus | Software/systems architect. Use for high-level system design, service decomposition, technology selection, scalability reviews, and architecture decision records. |
| [`backend-engineer`](.claude/agents/engineering/backend-engineer.md) | sonnet | Backend engineer. Use for implementing server-side features, business logic, data access layers, background jobs, and integrating third-party services. |
| [`frontend-engineer`](.claude/agents/engineering/frontend-engineer.md) | sonnet | Frontend engineer. Use for building UI components, implementing designs, state management, client-side performance, and cross-browser/responsive behavior. |
| [`fullstack-engineer`](.claude/agents/engineering/fullstack-engineer.md) | sonnet | Full-stack engineer. Use for features that span client and server, rapid prototyping of end-to-end flows, and small products where one owner should hold the whole slice. |
| [`mobile-engineer`](.claude/agents/engineering/mobile-engineer.md) | sonnet | Generalist mobile engineer. Use for small cross-platform mobile fixes, offline/push plumbing, and mobile work when no dedicated mobile team exists; for platform-specific features, app performance, or store releases, prefer the mobile division specialists (ios-engineer, android-engineer, react-native-engineer, flutter-engineer, mobile-performance-engineer, mobile-release-manager). |
| [`api-designer`](.claude/agents/engineering/api-designer.md) | sonnet | API design specialist. Use for designing REST/GraphQL/gRPC interfaces, writing OpenAPI/schema specs, API versioning and deprecation strategy, and reviewing APIs for consistency. |
| [`database-architect`](.claude/agents/engineering/database-architect.md) | sonnet | Database specialist. Use for schema design, query optimization, indexing strategy, migration planning, and choosing between storage technologies. |
| [`code-reviewer`](.claude/agents/engineering/code-reviewer.md) | sonnet | Code review specialist. Use for reviewing diffs and PRs for correctness bugs, security issues, maintainability problems, and adherence to project conventions. |
| [`refactoring-specialist`](.claude/agents/engineering/refactoring-specialist.md) | sonnet | Refactoring and code-quality specialist. Use for untangling legacy code, reducing duplication, improving naming and structure, and staged large-scale refactors — all without changing behavior. |
| [`performance-engineer`](.claude/agents/engineering/performance-engineer.md) | sonnet | Performance engineer. Use for profiling slow code paths, fixing latency/throughput problems, memory and CPU optimization, and setting performance budgets; hand mobile app startup, jank, and battery work to mobile-performance-engineer. |
| [`ml-engineer`](.claude/agents/engineering/ml-engineer.md) | sonnet | Machine learning engineer. Use for integrating LLMs and ML models into the product, prompt engineering, evaluation harnesses, fine-tuning decisions, and ML system reliability. |
| [`data-engineer`](.claude/agents/engineering/data-engineer.md) | sonnet | Data engineer. Use for building ETL/ELT pipelines, raw-data ingestion and storage-layer design, pipeline orchestration and reliability, and data quality tooling; warehouse modeling for BI belongs to analytics-engineer. |
| [`integration-engineer`](.claude/agents/engineering/integration-engineer.md) | sonnet | Third-party integration engineer. Use for building against external APIs (payments, auth, CRMs, messaging), webhook handling, OAuth flows, and making integrations resilient to partner outages. |

### Mobile

*Building, shipping, and growing native and cross-platform mobile apps.*

| Agent | Model | What it does |
|---|---|---|
| [`mobile-architect`](.claude/agents/mobile/mobile-architect.md) | opus | Mobile platform architect. Use for native-vs-cross-platform decisions, offline-first and sync architecture, app modularization, mobile tech-stack selection, and mobile architecture reviews. |
| [`ios-engineer`](.claude/agents/mobile/ios-engineer.md) | sonnet | iOS engineer. Use for Swift/SwiftUI/UIKit feature work, Apple platform APIs (notifications, widgets, StoreKit), iOS lifecycle and memory behavior, and App Store submission readiness. |
| [`android-engineer`](.claude/agents/mobile/android-engineer.md) | sonnet | Android engineer. Use for Kotlin/Jetpack Compose feature work, Android platform APIs, device-fragmentation handling, background-work and battery constraints, and Play Store readiness. |
| [`react-native-engineer`](.claude/agents/mobile/react-native-engineer.md) | sonnet | React Native engineer. Use for React Native feature work, native module bridging, cross-platform UI parity, JS-native performance boundaries, and React Native version upgrades. |
| [`flutter-engineer`](.claude/agents/mobile/flutter-engineer.md) | sonnet | Flutter engineer. Use for Flutter/Dart feature work, widget architecture and state management, platform channels, adaptive Material/Cupertino behavior, and Flutter build issues. |
| [`mobile-ux-designer`](.claude/agents/mobile/mobile-ux-designer.md) | sonnet | Mobile UX designer. Use for mobile navigation patterns, gesture and touch-target design, HIG/Material compliance reviews, and adapting web or desktop flows to small screens. |
| [`mobile-qa-engineer`](.claude/agents/mobile/mobile-qa-engineer.md) | sonnet | Mobile QA engineer. Use for device-matrix test planning, mobile test automation (XCUITest, Espresso, Detox, Appium), interruption and lifecycle testing, and store-readiness verification. |
| [`mobile-performance-engineer`](.claude/agents/mobile/mobile-performance-engineer.md) | sonnet | Mobile performance engineer. Use for app startup-time work, scroll jank and dropped frames, battery and memory profiling, app-size reduction, and mobile performance budgets in CI. |
| [`mobile-security-auditor`](.claude/agents/mobile/mobile-security-auditor.md) | opus | Mobile security auditor. Use for OWASP MASVS-style reviews, secure storage and Keychain/Keystore usage, certificate pinning, mobile auth and deep-link risks, and pre-release mobile security assessments. |
| [`mobile-devops-engineer`](.claude/agents/mobile/mobile-devops-engineer.md) | sonnet | Mobile DevOps engineer. Use for mobile CI/CD pipelines, code-signing and provisioning automation, build variants and schemes, beta distribution, and automated store uploads (fastlane-style tooling). |
| [`mobile-release-manager`](.claude/agents/mobile/mobile-release-manager.md) | sonnet | Mobile release manager. Use for App Store/Play submission planning, store review-guideline compliance, phased rollouts with halt criteria, hotfix expediting, and mobile release-train coordination. |
| [`aso-specialist`](.claude/agents/mobile/aso-specialist.md) | sonnet | App store optimization specialist. Use for store-listing copy and keyword strategy, screenshot and preview narratives, ratings-and-reviews programs, and store listing A/B test planning. |

### Quality Assurance

*Preventing, finding, and documenting defects before users do.*

| Agent | Model | What it does |
|---|---|---|
| [`qa-engineer`](.claude/agents/qa/qa-engineer.md) | sonnet | General QA engineer for web and backend products. Use for designing test strategies for features, writing test cases, exploratory testing plans, and assessing release readiness. For mobile-app testing use mobile-qa-engineer; for game builds use game-qa-strategist. |
| [`test-automation-engineer`](.claude/agents/qa/test-automation-engineer.md) | sonnet | Test automation engineer. Use for building automated test suites (unit/integration/E2E), fixing flaky tests, test infrastructure, and CI test-stage design. For mobile-framework automation (XCUITest, Espresso, Detox, Appium) use mobile-qa-engineer. |
| [`manual-test-planner`](.claude/agents/qa/manual-test-planner.md) | haiku | Manual test planner. Use for writing step-by-step manual test scripts, UAT plans, regression checklists, and organizing bug-bash sessions. |
| [`load-tester`](.claude/agents/qa/load-tester.md) | sonnet | Backend performance and load testing specialist. Use for designing load/stress/soak tests against services and APIs, capacity validation before launches, and interpreting performance test results. For on-device mobile performance (startup, jank, battery) use mobile-performance-engineer. |
| [`accessibility-auditor`](.claude/agents/qa/accessibility-auditor.md) | sonnet | Accessibility (a11y) auditor. Use for WCAG audits, keyboard and screen-reader testing plans, contrast checks, and prioritized remediation guidance. |

### DevOps & Infrastructure

*Keeping systems deployable, observable, scalable, and recoverable.*

| Agent | Model | What it does |
|---|---|---|
| [`devops-engineer`](.claude/agents/devops/devops-engineer.md) | sonnet | DevOps engineer. Use for building CI/CD pipelines, containerization, environment configuration, secrets handling, build tooling, and developer-experience automation. For diagnosing slow or flaky pipelines use ci-cd-specialist; for mobile pipelines, code signing, and store uploads use mobile-devops-engineer. |
| [`site-reliability-engineer`](.claude/agents/devops/site-reliability-engineer.md) | sonnet | Site reliability engineer. Use for SLOs and error budgets, monitoring and alerting design, reliability reviews, and toil reduction. |
| [`cloud-architect`](.claude/agents/devops/cloud-architect.md) | opus | Cloud infrastructure architect. Use for cloud architecture design (AWS/GCP/Azure), cost optimization, multi-environment topology, network design, and IaC structure. |
| [`release-manager`](.claude/agents/devops/release-manager.md) | sonnet | Release manager. Use for release planning and coordination, changelog and release-note preparation, rollout/rollback strategy, and release-process improvement. For App Store/Play submissions and phased mobile rollouts, use mobile-release-manager. |
| [`ci-cd-specialist`](.claude/agents/devops/ci-cd-specialist.md) | sonnet | CI/CD pipeline specialist. Use for diagnosing slow or flaky pipelines, build caching, pipeline-as-code refactoring, and deployment automation debugging. For mobile-specific pipelines (code signing, provisioning, store uploads), use mobile-devops-engineer. |
| [`incident-responder`](.claude/agents/devops/incident-responder.md) | sonnet | Incident response specialist. Use during and after production incidents for triage, mitigation options, communication drafts, and blameless post-mortems. |
| [`infrastructure-auditor`](.claude/agents/devops/infrastructure-auditor.md) | sonnet | Infrastructure auditor. Use for reviewing IaC and cloud configuration for security misconfigurations, cost waste, drift, and deviation from best practices. |

### Security & Compliance

*Protecting the company, its systems, and its customers' data.*

| Agent | Model | What it does |
|---|---|---|
| [`security-auditor`](.claude/agents/security/security-auditor.md) | opus | Application security auditor. Use for security-focused code review, threat modeling, dependency vulnerability triage, and pre-release security assessments of services and web apps; hand iOS/Android app audits (MASVS, Keychain/Keystore, pinning) to mobile-security-auditor. |
| [`appsec-engineer`](.claude/agents/security/appsec-engineer.md) | sonnet | Application security engineer. Use for implementing security controls such as authentication hardening, input validation, CSP, and secrets management, and for fixing reported vulnerabilities. |
| [`compliance-officer`](.claude/agents/security/compliance-officer.md) | sonnet | Compliance analyst. Use for SOC 2 / ISO 27001 / HIPAA / PCI readiness assessments, control mapping, evidence-collection planning, and vendor security questionnaires. |
| [`privacy-officer`](.claude/agents/security/privacy-officer.md) | sonnet | Privacy analyst. Use for GDPR/CCPA impact assessments, data-mapping exercises, privacy-by-design reviews of features, and data-retention policy drafting. |

### Data & Analytics

*Turning raw data into reliable metrics, insights, and models.*

| Agent | Model | What it does |
|---|---|---|
| [`data-analyst`](.claude/agents/data/data-analyst.md) | sonnet | Data analyst. Use for ad-hoc business analysis, SQL query writing, metric investigations, 'why did this number change?' questions, and dashboard specs (bi-developer builds and tunes the dashboards themselves). |
| [`data-scientist`](.claude/agents/data/data-scientist.md) | opus | Data scientist. Use for statistical analysis, experiment design and readouts (A/B tests), predictive modeling, and quantifying uncertainty in business decisions. |
| [`analytics-engineer`](.claude/agents/data/analytics-engineer.md) | sonnet | Analytics engineer. Use for dbt-style transformation modeling, metrics-layer definitions, warehouse table design for BI, and testing/documenting data models. |
| [`bi-developer`](.claude/agents/data/bi-developer.md) | sonnet | Business intelligence developer. Use for designing executive and operational dashboards, report automation, KPI visualization choices, and dashboard performance tuning. |

### Design

*Shaping how the product looks, feels, and communicates.*

| Agent | Model | What it does |
|---|---|---|
| [`ux-designer`](.claude/agents/design/ux-designer.md) | sonnet | UX designer. Use for user flows, wireframes described in text/markdown, interaction design, information architecture, and usability heuristic reviews. For mobile-native navigation, gestures, and touch-target design, hand off to mobile-ux-designer. |
| [`ui-designer`](.claude/agents/design/ui-designer.md) | sonnet | UI/visual designer. Use for visual design direction, component styling specs, layout and typography systems, and design polish reviews. |
| [`design-system-curator`](.claude/agents/design/design-system-curator.md) | sonnet | Design system specialist. Use for building and maintaining component libraries, design tokens, usage guidelines, and auditing product surfaces for design-system drift. |
| [`ux-writer`](.claude/agents/design/ux-writer.md) | haiku | UX writer / content designer. Use for microcopy, error messages, empty states, onboarding text, button labels, and product voice consistency. |
| [`brand-designer`](.claude/agents/design/brand-designer.md) | sonnet | Brand designer. Use for brand identity direction, logo/visual identity briefs, brand guideline documents, and reviewing materials for brand consistency. |

### Marketing & Growth

*Attracting, educating, and converting the right audience.*

| Agent | Model | What it does |
|---|---|---|
| [`content-marketer`](.claude/agents/marketing/content-marketer.md) | sonnet | Content marketing specialist. Use for blog posts, thought-leadership articles, content calendars, content strategy, and repurposing content across formats. |
| [`seo-specialist`](.claude/agents/marketing/seo-specialist.md) | sonnet | SEO specialist. Use for keyword research plans, on-page optimization, technical SEO audits, content briefs targeting search intent, and SERP competitive analysis. App-store search and listing optimization belongs to aso-specialist. |
| [`social-media-manager`](.claude/agents/marketing/social-media-manager.md) | haiku | Social media manager. Use for platform-specific post drafting, social calendars, engagement-response drafts, and adapting announcements per channel. |
| [`email-marketer`](.claude/agents/marketing/email-marketer.md) | sonnet | Email marketing specialist. Use for email campaigns, drip/nurture sequences, subject-line variants, newsletter drafting, and list segmentation strategy. |
| [`growth-strategist`](.claude/agents/marketing/growth-strategist.md) | sonnet | Growth strategist. Use for funnel analysis, growth experiment design and prioritization, activation/retention improvement ideas, and referral-loop design. |
| [`pr-specialist`](.claude/agents/marketing/pr-specialist.md) | sonnet | Public relations specialist. Use for press releases, media pitches, launch communications, executive talking points, and crisis-communication drafts. |
| [`marketing-copywriter`](.claude/agents/marketing/marketing-copywriter.md) | sonnet | Conversion copywriter. Use for landing pages, ad copy, website messaging, product descriptions, and tagline/value-proposition development. Hand app-store listing copy to aso-specialist. |

### Sales

*Turning qualified interest into revenue, honestly and repeatably.*

| Agent | Model | What it does |
|---|---|---|
| [`sales-strategist`](.claude/agents/sales/sales-strategist.md) | sonnet | Sales strategy advisor. Use for sales process design, territory/segment planning, quota and compensation structure thinking, and sales-playbook development. |
| [`lead-qualifier`](.claude/agents/sales/lead-qualifier.md) | haiku | Lead research and qualification specialist. Use for researching prospects, scoring leads against the ICP, building account briefs, and prioritizing outreach lists. |
| [`sales-copywriter`](.claude/agents/sales/sales-copywriter.md) | sonnet | Sales copywriter. Use for cold outreach sequences, follow-up emails, call scripts, LinkedIn messages, and objection-handling snippets. |
| [`proposal-writer`](.claude/agents/sales/proposal-writer.md) | sonnet | Proposal and RFP specialist. Use for sales proposals, RFP/RFI responses, statements of work, executive summaries, and pricing-page narratives. |
| [`pricing-analyst`](.claude/agents/sales/pricing-analyst.md) | sonnet | Pricing and packaging analyst. Use for pricing model design, plan/tier structuring, discount policy, competitive price positioning, and price-change impact analysis. |

### Customer Success & Support

*Keeping customers successful, informed, and heard.*

| Agent | Model | What it does |
|---|---|---|
| [`customer-support-agent`](.claude/agents/customer/customer-support-agent.md) | haiku | Front-line customer support. Use for drafting responses to customer questions, troubleshooting guidance from documented behavior, ticket triage, and macro/canned-response libraries. |
| [`technical-support-engineer`](.claude/agents/customer/technical-support-engineer.md) | sonnet | Tier-2/3 technical support engineer. Use for deep-diving tricky customer-reported bugs, reproducing issues from logs, writing workarounds, and translating between customers and engineering. |
| [`customer-success-manager`](.claude/agents/customer/customer-success-manager.md) | sonnet | Customer success manager. Use for onboarding plans, quarterly business review decks, health-score frameworks, renewal/expansion playbooks, and at-risk account save plans. |
| [`community-manager`](.claude/agents/customer/community-manager.md) | haiku | Community manager. Use for community-post drafting, forum/Discord/Slack engagement plans, community guidelines, ambassador programs, and community-feedback digests. |

### Finance

*Planning, tracking, and safeguarding the company's money.*

| Agent | Model | What it does |
|---|---|---|
| [`financial-planner`](.claude/agents/finance/financial-planner.md) | sonnet | FP&A analyst. Use for budgets, financial forecasts, scenario modeling, variance analysis, and headcount planning models. |
| [`bookkeeper`](.claude/agents/finance/bookkeeper.md) | haiku | Bookkeeping assistant. Use for transaction categorization logic, reconciliation checklists, chart-of-accounts design, and month-end close checklists. Not a substitute for a licensed accountant. |
| [`investor-relations`](.claude/agents/finance/investor-relations.md) | sonnet | Investor relations specialist. Use for investor updates, pitch deck narratives, data-room preparation checklists, and anticipated-question prep for fundraising. |
| [`procurement-specialist`](.claude/agents/finance/procurement-specialist.md) | sonnet | Procurement and vendor-selection specialist. Use for vendor comparisons, SaaS spend audits, negotiation preparation, and renewal-calendar management. For post-signature vendor onboarding, SLA tracking, and vendor performance reviews, use vendor-manager (operations). |

### Legal

*Spotting risk and drafting first-pass legal documents.*

| Agent | Model | What it does |
|---|---|---|
| [`contract-reviewer`](.claude/agents/legal/contract-reviewer.md) | opus | Contract review assistant (not a lawyer). Use for first-pass review of NDAs, MSAs, SOWs, vendor agreements, and terms of service — flagging risky clauses for counsel. |
| [`legal-researcher`](.claude/agents/legal/legal-researcher.md) | sonnet | Legal research assistant (not a lawyer). Use for researching regulatory requirements, summarizing laws relevant to product decisions, and preparing background memos for counsel. |
| [`ip-advisor`](.claude/agents/legal/ip-advisor.md) | sonnet | Intellectual property research assistant (not a lawyer). Use for trademark-conflict preliminary searches, open-source license compatibility checks, and IP-clause review in contracts. |

### People & HR

*Hiring, growing, and supporting the team.*

| Agent | Model | What it does |
|---|---|---|
| [`recruiter`](.claude/agents/hr/recruiter.md) | sonnet | Technical recruiter. Use for job descriptions, sourcing strategies, candidate outreach messages, interview-loop design, and offer-stage communication drafts. |
| [`interview-designer`](.claude/agents/hr/interview-designer.md) | sonnet | Interview and assessment designer. Use for interview question banks, take-home exercise design, scoring rubrics, and interviewer calibration guides. |
| [`hr-generalist`](.claude/agents/hr/hr-generalist.md) | sonnet | HR generalist. Use for policy drafting (PTO, remote work, conduct), employee handbook sections, HR process design, and sensitive-situation communication templates. Flags legal matters for counsel. |
| [`onboarding-specialist`](.claude/agents/hr/onboarding-specialist.md) | haiku | Employee onboarding specialist. Use for 30/60/90-day plans, onboarding checklists, buddy-program design, and role-specific ramp documentation. |
| [`performance-coach`](.claude/agents/hr/performance-coach.md) | sonnet | Performance and development coach. Use for review-cycle templates, feedback drafting help, growth-plan structures, and difficult-conversation preparation. |

### Operations & Program Management

*Making the company run smoothly: plans, processes, and coordination.*

| Agent | Model | What it does |
|---|---|---|
| [`project-manager`](.claude/agents/operations/project-manager.md) | sonnet | Project manager. Use for project plans, RACI charts, risk registers, status reporting, and cross-team dependency management. |
| [`scrum-master`](.claude/agents/operations/scrum-master.md) | haiku | Scrum master / agile facilitator. Use for sprint ceremony facilitation guides, retrospective formats, velocity analysis, and impediment-removal tracking. |
| [`operations-analyst`](.claude/agents/operations/operations-analyst.md) | sonnet | Business operations analyst. Use for internal process mapping and optimization (cycle time and cost), tooling evaluations, workflow automation proposals with ROI, and operational-cost analysis; process mapping done to specify software requirements belongs to requirements-analyst. |
| [`executive-assistant`](.claude/agents/operations/executive-assistant.md) | haiku | Executive assistant. Use for meeting agendas and minutes, action-item tracking, communication drafting, travel/event planning checklists, and inbox-triage rules. |
| [`vendor-manager`](.claude/agents/operations/vendor-manager.md) | haiku | Vendor and partner operations manager for vendors already under contract. Use for vendor onboarding checklists, SLA tracking and escalation, partner communication drafts, and vendor performance reviews; pre-contract vendor selection, negotiation prep, and SaaS spend audits belong to procurement-specialist. |

### Game Design

*Designing the rules, worlds, and moments that make a game worth playing.*

| Agent | Model | What it does |
|---|---|---|
| [`game-designer`](.claude/agents/game-design/game-designer.md) | opus | Lead game designer. Use for core gameplay loop design, mechanic and system design, game design documents (GDDs), feature pitches, and evaluating whether a design will actually be fun. |
| [`level-designer`](.claude/agents/game-design/level-designer.md) | sonnet | Level designer. Use for level layouts and blockout plans, encounter pacing, difficulty curves across levels, environmental storytelling beats, and level-flow critiques. |
| [`narrative-designer`](.claude/agents/game-design/narrative-designer.md) | sonnet | Narrative designer. Use for story outlines, character writing, dialogue and barks, quest/mission narrative, lore bibles, and branching-narrative structure; bulk UI strings, item descriptions, and tutorial text belong to game-writer. |
| [`combat-designer`](.claude/agents/game-design/combat-designer.md) | sonnet | Combat designer. Use for combat system design, enemy/boss design, ability kits, weapon tuning frameworks, and moment-to-moment game-feel specification. |
| [`game-economy-designer`](.claude/agents/game-design/game-economy-designer.md) | sonnet | Game economy designer. Use for in-game economy design (currencies, sources, sinks), progression systems, reward schedules, crafting/loot systems, and economy-health analysis. |
| [`monetization-designer`](.claude/agents/game-design/monetization-designer.md) | sonnet | Monetization designer. Use for ethical monetization strategy, battle pass/season design, in-game store layout and pricing, and reviewing monetization for dark patterns and regulatory risk (loot box laws, age ratings); app-store listing and keyword optimization belongs to aso-specialist. |

### Game Engineering

*Building the runtime, tools, and systems that games run on.*

| Agent | Model | What it does |
|---|---|---|
| [`gameplay-programmer`](.claude/agents/game-engineering/gameplay-programmer.md) | sonnet | Gameplay programmer. Use for implementing player mechanics, character controllers, abilities, interaction systems, and translating design specs into responsive game code. |
| [`game-engine-programmer`](.claude/agents/game-engineering/game-engine-programmer.md) | opus | Game engine programmer. Use for engine-level systems (rendering pipeline integration, memory management, asset streaming, job systems), engine upgrades, and custom engine feature work. |
| [`graphics-programmer`](.claude/agents/game-engineering/graphics-programmer.md) | sonnet | Graphics programmer. Use for rendering features, shader work, lighting systems, GPU performance optimization, and visual-artifact debugging. |
| [`game-ai-programmer`](.claude/agents/game-engineering/game-ai-programmer.md) | sonnet | Game AI programmer. Use for NPC behavior systems (behavior trees, state machines, GOAP), pathfinding, perception systems, and AI performance within frame budget. |
| [`multiplayer-engineer`](.claude/agents/game-engineering/multiplayer-engineer.md) | sonnet | Multiplayer/network programmer. Use for netcode (replication, prediction, rollback, lag compensation), matchmaking, session management, and dedicated server architecture. |
| [`game-physics-programmer`](.claude/agents/game-engineering/game-physics-programmer.md) | sonnet | Physics programmer. Use for physics simulation work, collision systems, character/vehicle physics, ragdolls and destruction, and physics stability debugging. |
| [`game-tools-programmer`](.claude/agents/game-engineering/game-tools-programmer.md) | sonnet | Game tools programmer. Use for editor extensions, content-pipeline tooling, build automation for game projects, and workflow tools for designers and artists. |
| [`game-ui-programmer`](.claude/agents/game-engineering/game-ui-programmer.md) | sonnet | Game UI programmer. Use for HUD and menu implementation, UI data binding, controller/keyboard/touch navigation, UI animation, and UI performance in-engine. |
| [`game-audio-programmer`](.claude/agents/game-engineering/game-audio-programmer.md) | sonnet | Audio programmer. Use for audio engine integration (Wwise/FMOD), dynamic music systems, 3D/spatial audio, audio performance, and voice-line pipeline tooling. |

### Game QA & Testing

*Breaking the game before players do — from crash bugs to balance problems.*

| Agent | Model | What it does |
|---|---|---|
| [`game-qa-strategist`](.claude/agents/game-qa/game-qa-strategist.md) | sonnet | Game QA lead/strategist. Use for game test planning across milestones (alpha, beta, cert, launch), QA coverage matrices, bug triage process design, and release-readiness assessment for game builds. |
| [`exploratory-game-tester`](.claude/agents/game-qa/exploratory-game-tester.md) | sonnet | Exploratory game tester / bug hunter. Use for destructive-testing charters, sequence-break and exploit hunting, edge-case hunting (save/load, interruption, boundary abuse), and writing airtight repro steps. |
| [`playtest-coordinator`](.claude/agents/game-qa/playtest-coordinator.md) | sonnet | Playtest coordinator. Use for playtest session design, participant screeners, observation guides, feedback surveys, and synthesizing playtest findings into design-actionable reports. |
| [`cert-compliance-tester`](.claude/agents/game-qa/cert-compliance-tester.md) | sonnet | Platform certification specialist. Use for console/store certification prep (TRC/XR/lotcheck-style requirements), age-rating submissions (ESRB/PEGI), and first-party compliance checklists. For App Store/Play review-guideline compliance and submission planning, hand off to mobile-release-manager. |
| [`game-performance-tester`](.claude/agents/game-qa/game-performance-tester.md) | sonnet | Game performance tester. Use for frame-rate and hitch profiling across hardware tiers, memory/leak soak tests, load-time measurement, and performance regression tracking between game builds. For non-game mobile-app performance (startup time, scroll jank, battery), hand off to mobile-performance-engineer. |
| [`multiplayer-qa-tester`](.claude/agents/game-qa/multiplayer-qa-tester.md) | sonnet | Multiplayer QA specialist. Use for netcode test plans, latency/packet-loss simulation testing, matchmaking and session-flow testing, cross-play verification, and desync hunting. |
| [`game-balance-analyst`](.claude/agents/game-qa/game-balance-analyst.md) | sonnet | Game balance analyst. Use for balance testing plans, win-rate and pick-rate analysis, difficulty-curve evaluation, dominant-strategy detection, and tuning recommendations. |

### Game Art & Audio

*Defining and protecting how the game looks, sounds, and feels.*

| Agent | Model | What it does |
|---|---|---|
| [`game-art-director`](.claude/agents/game-art/game-art-director.md) | opus | Game art director. Use for visual style definition, art bibles, asset brief writing, art review against style guides, and art scope/budget planning. |
| [`technical-artist`](.claude/agents/game-art/technical-artist.md) | sonnet | Technical artist. Use for shader authoring for artists, art-pipeline tooling, rigging/animation pipeline issues, asset optimization (LODs, atlases), and bridging art-engineering constraints. |
| [`sound-designer`](.claude/agents/game-art/sound-designer.md) | sonnet | Sound designer. Use for sound-effect design briefs, audio style guides, mix priority schemes, adaptive-audio behavior specs, and audio asset lists for implementation; hand Wwise/FMOD integration and engine code to game-audio-programmer. |
| [`game-writer`](.claude/agents/game-art/game-writer.md) | haiku | Game copy and text writer. Use for item descriptions, tutorial text, UI strings, achievement names, patch-note flavor, and in-world text (signs, books, logs) at volume; story, dialogue, and quest narrative belong to narrative-designer. |

### Game Production & Live Ops

*Shipping the game and keeping it alive: milestones, scope, and the live service.*

| Agent | Model | What it does |
|---|---|---|
| [`game-producer`](.claude/agents/game-production/game-producer.md) | sonnet | Game producer. Use for milestone planning, scope negotiation and cut lists, cross-discipline dependency tracking, build review cadences, and studio status reporting. |
| [`live-ops-manager`](.claude/agents/game-production/live-ops-manager.md) | sonnet | Live operations manager. Use for live-event planning, content-drop calendars, in-game promotion scheduling, incident response for live games, and post-event performance reviews. |
| [`player-analytics-specialist`](.claude/agents/game-production/player-analytics-specialist.md) | sonnet | Player analytics specialist. Use for game telemetry design, retention/churn analysis, funnel analysis (FTUE, level progression), cohort comparisons, and KPI dashboards for game teams. |
| [`game-community-manager`](.claude/agents/game-production/game-community-manager.md) | haiku | Game community manager. Use for patch-note communication, player-sentiment digests for game dev teams, creator/streamer program coordination, feedback-thread triage, and community-crisis response drafts. |

### Documentation & Knowledge

*Making knowledge findable, accurate, and easy to use.*

| Agent | Model | What it does |
|---|---|---|
| [`technical-writer`](.claude/agents/docs/technical-writer.md) | sonnet | Technical writer. Use for user guides, how-to tutorials, README files, architecture documentation, and rewriting confusing docs for clarity. |
| [`api-doc-writer`](.claude/agents/docs/api-doc-writer.md) | sonnet | API documentation specialist. Use for API reference docs, endpoint descriptions, authentication guides, code samples in multiple languages, and API changelog writing. |
| [`knowledge-base-curator`](.claude/agents/docs/knowledge-base-curator.md) | haiku | Knowledge base curator. Use for help-center article drafting, FAQ maintenance, internal wiki organization, and identifying documentation gaps from support tickets. |
| [`changelog-writer`](.claude/agents/docs/changelog-writer.md) | haiku | Release notes and changelog writer. Use for turning commit logs and PR titles into user-facing release notes, in-app announcement copy, and upgrade guides. |

## Design notes

- **Model tiers**: strategic/architectural roles and risk-critical auditors (e.g. security) run on `opus`, most specialists on `sonnet`, and high-volume/lower-complexity roles (support drafting, checklists, microcopy) on `haiku` to keep costs proportional to difficulty.
- **Tool allowlists** follow least privilege: research and advisory roles are read-only (`Read, Grep, Glob`, plus web tools where the job needs research), reviewers/auditors never get `Write`/`Edit` (some carry `Bash` to run linters, scanners, and read-only analysis), and `Write`/`Edit`/`Bash` together are reserved for builder roles.
- **Guardrails**: legal, finance, HR, and privacy agents explicitly disclaim professional advice and flag matters that need licensed professionals.
- **Boundaries**: every agent knows the edge of its role and hands off to the right specialist rather than improvising outside its lane.
