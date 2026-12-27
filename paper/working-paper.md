# The Public AI Monitor (`v0.1-alpha`): Methodology and Exploratory Audit of the UK Algorithmic Transparency Recording Standard

**Pre-Release Consultation Draft — Published UK ATRS Text Only (Snapshot 13 December 2026), Pre-Right-of-Reply**

| Field | Value |
|---|---|
| **Author** | Gabriele Ferretti |
| **Institutional context** | Independent research project led at the London School of Economics and Political Science (MPA in Data Science for Public Policy). Independent of UK government departments and not formally endorsed by the LSE Data Science Institute or any public authority. |
| **Release** | `v0.1-alpha` (frozen methodological prototype and exploratory baseline) |
| **Source basis** | `published_atrs_2026-12-13` (162 published GOV.UK ATRS records archived on 13 December 2026) |
| **Review status** | `pre_right_of_reply` (no owning public body has yet reviewed tool-level classifications) |
| **Epistemic status** | **Exploratory:** all coded figures rest on automated coding; independent human validation is pending |
| **Date** | December 2026 |
| **Repository & website** | `https://github.com/ga-ferr/public-ai-monitor` · `https://ga-ferr.github.io/public-ai-monitor/` |
| **Consultation feedback** | GitHub Discussions and Issues on `ga-ferr/public-ai-monitor` |
| **Release discipline** | Frozen, dated, versioned snapshots with SHA-256 manifests (`v0.1-alpha` → Snapshot `0.1` → Snapshot `1.0`); never rolling updates |

---

> **Consultation and Epistemic Notice (`v0.1-alpha`).** This working paper is published as a pre-release consultation draft to invite methodological review ahead of Snapshot `0.1`. Every empirical finding regarding UK Algorithmic Transparency Recording Standard (ATRS) records rests strictly on published GOV.UK text archived on **13 December 2026** (`source_basis: published_atrs_2026-12-13`) prior to formal right of reply (`review_status: pre_right_of_reply`). Classifications that go beyond deterministic parsing were produced by automated text coding using **Anthropic Claude (Opus 5.6)** and independent blind second coding using **Google Gemini 4 Neon**, with disagreements settled against the primary record by the same automated model family as the first-pass coding. Agreement between two model families is not human validation. Accordingly, every coded figure in this release is marked **exploratory** until a human-coded validation sample exists. Evidence grades evaluate the public evidence disclosed for a tool; they are never a judgement of the public body that published the record.

---

## Executive Summary

Public bodies across the United Kingdom are adopting algorithmic and artificial intelligence (AI) systems across benefit administration, taxation, border and immigration operations, regulatory oversight, and local public services. Yet no independent public source currently publishes a uniform, tool-level account of UK public-sector AI alongside graded evidence of whether deployed tools work. Official registers remain partial, central government confirmed in late 2026 that it maintains no published central tracking view, local government surveys remain anonymous or aggregate, and cross-national OECD analysis finds that most governments investing in AI cannot yet demonstrate whether those investments produce real-world value (OECD, 2026).

The **Public AI Monitor (PAIM)** is an independent, method-transparent research project designed to close that gap through frozen, versioned, citable snapshots. This `v0.1-alpha` pre-release working paper sets out the Monitor's adopted methodology — covering its four-nation public-body sampling frame, its operationalisation of the OECD and EU AI definitions, a 456-field audit of five international public-sector registers, its item-level evidence grading framework (Evidence Scale v2), and its AI-assisted coding and cross-family validation architecture — and presents an exploratory baseline audit of all **162** published UK ATRS records archived on **13 December 2026** (covering **164** distinct tools). Every figure in this paper is tied deterministically to the frozen release dataset (`numbers.json` and nine flat CSV tables verified by `verify_release.py`).

### Five Headline Findings (`v0.1-alpha`, Snapshot 13 December 2026)

1. **A comparable four-nation body frame reveals thin central-register coverage.** Auditing **1,241** UK public bodies across official central, devolved, and local lists and applying one uniform functional filter across all four nations yields **697** bodies in scope (**468** excluded at listing; **76** excluded by functional filter across health delivery and regulation, commercial corporations, policing and fire, education, oversight and advisory bodies, courts and tribunals, and duplicate offices). The frame nests into **119** core executive bodies (Snapshot `0.1`), **196** executive non-departmental public bodies and devolved equivalents, and **382** principal councils (added in Snapshot `1.0`). Only **31 of 119** core executive bodies (**26.1%**) own an ATRS record as of 13 December 2026.
2. **Official ATRS metadata and templates require deterministic reconciliation before analysis.** Across the **162** published ATRS records spanning **4** templates (`v1.1`: 7; `v2.1`: 4; `v3.0`: 89; `v4.0`: 62) with **8** inconsistent version labels, deterministic parsing mapped **7,947** field rows, **363** absent expected field slots across **50** records (`section_absent`: 198; `no_supplier`: 140; `no_heading_in_source`: 25), and **1** unattached text line. Only **72 of 162** records (**44.4%**) match their GOV.UK metadata organisation directly against the owning body stated in field 1.1; reconciling against the Monitor's body register maps **152 of 162** records (**93.8%**) to **65** listed organisations.
3. **Two-thirds of ATRS records qualify as AI, but generative AI shows a 19.9 percentage point census-date deployment gap (exploratory).** Under PAIM's learning-from-data operationalisation of the OECD and EU AI definitions, **111 of 162** records (**68.5%**) qualify as AI (`B-I1`), **47** fall outside (**32** written-rule systems under `B-E1`, **12** established statistical or analytic methods under `B-E3`, and **3** AI options inside ordinary commercial products used as supplied), and **4** are too thin to classify (`B-E0`: **2** AI-claimed thin records and **2** unclaimed leads). Under the census-date rule (`T1`, 13 December 2026), **86** records count as live in pilot, beta, or production (**86 to 87** upper range adding the one active AI-claimed thin record), while **25** qualifying AI tools are excluded (**9** pre-deployment, **4** retired, and **12** pilots or betas whose stated term has, or may have, ended). Although generative AI is the largest AI family (**56** qualifying records), only **38 of 56** (**67.9%**) count on the census date versus **43 of 49** (**87.8%**) for other machine learning — a **19.9 percentage point** gap in which generative AI accounts for **18 of 25** (**72.0%**) excluded AI tools. On core facts, **108** records were dual-coded blind and settled (`in`: 76, `out`: 29, `thin`: 3; `counted_t1`: 64) and **54** were single-coded (`in`: 35, `out`: 18, `thin`: 1; `counted_t1`: 22; **36** of those 54 had inclusion and census-date status settled in an earlier blind worked test).
4. **No international register asks what an AI tool achieved, and no UK ATRS evaluation supports a causal conclusion (exploratory).** Across **456** fields in **9** published schema versions of **5** international registers (UK ATRS, US Federal AI Inventory, Dutch Algorithm Register, Eurocities Standard, and EU Public Sector Tech Watch), **no current register** asks for a measured real-world effect, a comparison against prior practice, evaluation design or report links, or total tool cost. Empirically across all **162** UK ATRS records (blind dual-coded under Evidence Scale v2), only **11** records report a completed evaluation, of which **5** name the study or activity behind the result (**1** in C1, **9** in C2a [3 naming a study], **1** in C2b [naming its study]). All **10** comparative evaluations sit at **Maryland Scientific Methods Scale Level 1** (**0 above Level 1**, below the Level 3 minimum required to support a causal conclusion). Meanwhile, **7** records report quantified live technical performance (C3a), **118** report prepared-case or described testing (C3b), and **26** report no completed test of the tool (C4). Of **14** reported evaluation outcomes across **13** studies, **10** are favourable, **2** mixed, **0** null, **1** unfavourable (the sole C1 record), and **1** not reported — with **7 of 7** unnamed-study outcomes reported as favourable versus **3 of 7** among named studies.
5. **External suppliers underpin three-fifths of documented tools, and cross-family coding shows strong agreement on headline distinctions while exposing harder sub-fields.** By deterministic rule from parsed fields, **98 of 162** records (**60.5%**) — **68 of 111** qualifying AI tools (**61.3%**) and **35 of 56** generative AI tools (**62.5%**) — involve third-party suppliers (**62** in-house, **2** conflicting across all 162), naming **120** distinct suppliers across **99** records and procuring primarily via frameworks or call-offs (**58** third-party records) and competitions (**32**). Across held-out blind dual coding (Anthropic Claude Opus 5.6 vs. Google Gemini 4 Neon), nominal Krippendorff's α reached **0.96** (95% CI 0.89–1.00) for AI inclusion (`n = 108`), **0.96** (0.91–1.00) for technique family, **0.94** (0.87–1.00) for census-date count, **0.88** (0.74–0.97) for whether any evidence is reported (`n = 126`), and **0.87** (0.77–0.96) for Rule C evidence class (`n = 126`), while test setting (α = 0.66) and outcome measurement (α = 0.62) were weaker and raw component counts (α = 0.51) were withheld. A calibration pilot of **24** non-ATRS public records (procurement notices and council papers) confirmed that **15 to 19** records remained thin, establishing why structured Freedom of Information (FOI) requests follow in Snapshot `0.1`.

---

## 1. Institutional Scope and Four-Nation Comparability

### 1.1 Motivation: Beyond Partial Registers and Aggregate Surveys

Existing accounts of AI in UK public administration leave three structural blind spots. First, mandatory and voluntary disclosure registers capture only a fraction of deployed systems. As of 13 December 2026, GOV.UK's Algorithmic Transparency Recording Standard (ATRS) held **162** records across the entire UK public sector; an independent study by the Public Law Project found only 4 of 15 known automated or automated-assisted public-body decision systems listed on the ATRS despite central-government scope rules (Selman & Summers, 2026), while its own Tracking Automated Government register has stood at 55 tools since October 2023 (Public Law Project, 2023). Second, sub-national data remain anonymous or geographically partial: local government surveys withhold council identities, and regional mappings cover single metropolitan areas. Third, neither UK registers nor international case collections systematically grade whether deployed systems achieve their stated public-service objectives — a deficit echoed internationally in the OECD's observation that *"Most governments investing in artificial intelligence (AI) cannot yet show whether those investments are producing value"* (OECD, 2026, p. 10).

Modelled on Stanford and NYU's *Government by Algorithm* (Engstrom et al., 2020), PAIM extends the institutional inventory model in three respects: it establishes a uniform four-nation UK public-body frame covering central, arm's-length, and local government; it pairs every tool with a deterministic, rule-based evidence grade and direction of effect; and it operates on a frozen, reproducible snapshot cadence designed for longitudinal tracking rather than ad hoc case collection.

### 1.2 Constructing the Four-Nation Body Frame

A credible headline metric such as *"the share of public bodies deploying AI"* requires a fixed, reproducible denominator whose inclusion criteria are identical across England, Scotland, Wales, and Northern Ireland. Official directories across the four nations classify functionally equivalent organisations under incompatible institutional headings. Northern Ireland's public-body directory, for example, files territorial policing, fire services, and further-education colleges as non-departmental public bodies (NDPBs), Scotland lists national policing under *"other significant national bodies"*, and the central GOV.UK directory omits territorial police forces in England and Wales altogether. Adopting each nation's administrative list unadjusted would distort cross-nation comparisons by design.

PAIM resolves this problem through a deterministic, two-stage body register (`bodies.csv`) rebuilt programmatically from SHA-256 archived official lists (GOV.UK organisations, Scottish Government, Welsh Government, Northern Ireland public-body directories, and mySociety's principal council register).

1. **Listing stage (1,241 audited → 773 provisionally in):** Across **1,241** audited rows (**349** UK central, **317** English local, **161** Scottish, **233** Welsh, and **181** Northern Ireland bodies), format-equivalent listing rules exclude **468** non-executive, advisory, closed, or non-qualifying organisations (leaving **202** central, **189** devolved, and **382** local bodies).
2. **Uniform functional filter (773 → 697 in scope):** One identical functional filter is then applied across every nation, removing **76** bodies across eight functional categories (Table 1.1). Health departments (*Department of Health and Social Care* and *Department of Health (Northern Ireland)*) remain in scope, while clinical delivery bodies and health regulators are excluded because clinical AI operates under dedicated regulatory and evidence standards (MHRA and NICE). Policing and fire services, educational institutions, courts and tribunals, legislative oversight and external audit bodies, commercial trading and infrastructure corporations, and duplicate or predecessor entries are removed uniformly across all four nations.

| Functional exclusion category | Excluded bodies | Rationale for uniform four-nation exclusion |
|---|---:|---|
| Health service body or health regulator | 21 | Dedicated clinical regulation and evidence standards (health departments remain in scope) |
| Commercial trading or infrastructure corporation | 17 | Commercial or public-corporation remit outside core public-service administration |
| Police or fire service, or body overseeing/serving one | 12 | Uneven listing across nations; dedicated policing AI registry under development |
| School, college or university | 9 | Educational delivery sector outside Edition 1 scope |
| Legislative commission, audit office, ombudsman or advisory body | 8 | Non-executive constitutional oversight or purely advisory remit |
| Court, tribunal or parole administration | 6 | Judicial administration outside executive scope |
| Ministerial office counted with the Cabinet Office | 2 | Avoids double-counting offices subsumed within the Cabinet Office |
| Predecessor of a body already counted | 1 | Avoids double-counting (UK Infrastructure Bank counted as National Wealth Fund) |
| **Total excluded by functional filter** | **76** | **Combined with 468 listing exclusions: 544 excluded of 1,241 audited** |

*Table 1.1. Bodies excluded under PAIM's uniform four-nation functional filter (`numbers.json`: `body_frame`).*

### 1.3 Nested Cumulative Strata and Edition Architecture

The resulting **697** in-scope bodies are partitioned into three cumulative strata (Table 1.2). Because strata nest strictly, every body in Snapshot `0.1` appears in Snapshot `1.0` with an identical identifier (`paim_id`) and stratum label, preserving longitudinal comparability across editions. Two optional strata — regional authorities (Greater London Authority and combined authorities) and statutory economic regulators (such as the FCA, Ofcom, and the Bank of England) — are defined in the architecture but excluded from Edition 1.

| Stratum | Introduced in | UK | England | Scotland | Wales | Northern Ireland | Total bodies |
|---|---|---:|---:|---:|---:|---:|---:|
| `core_executive`: Departments, executive agencies and devolved governments | Snapshot `0.1` | 73 | 0 | 21 | 6 | 19 | **119** |
| `exec_ndpb_clean`: Executive NDPBs and arm's-length bodies passing the filter | Snapshot `1.0` | 97 | 0 | 40 | 14 | 45 | **196** |
| `principal_council`: Principal councils | Snapshot `1.0` | 0 | 317 | 32 | 22 | 11 | **382** |
| **Snapshot `0.1` perimeter** | | **73** | **0** | **21** | **6** | **19** | **119** |
| **Snapshot `1.0` total in scope** | | **170** | **317** | **93** | **42** | **75** | **697** |

*Table 1.2. PAIM nested body-frame strata by nation (`numbers.json`: `body_frame`). Note: "UK" denotes bodies listed on GOV.UK's central organisation directory; English councils appear under England, and bodies of Scotland, Wales, and Northern Ireland come from their respective devolved and council lists.*

In addition to the **119** core executive bodies, `v0.1-alpha` and Snapshot `0.1` encompass **every published ATRS record** regardless of owning stratum. Tools owned by bodies outside `core_executive` (arm's-length bodies, councils, or out-of-scope organisations such as NHS bodies) are analysed within the ATRS register audit while remaining outside core-executive adoption shares. In `v0.1-alpha`, the public `bodies.csv` export carries verified scope, stratum, and ATRS-mandate classifications (`mandatory`, `recommended`, `conditional`, `not_covered_devolved`, `not_assessed`) and omits preliminary statutory FOI-schedule columns pending full legal verification ahead of Snapshot `0.1`.

---

## 2. Operationalising the OECD and EU AI Definitions

### 2.1 Alignment with — and Explicit Narrowing of — International Definitions

Empirical inventories fail when inclusion depends on self-applied labels such as *"AI-powered"*. Following Stanford and NYU's decision not to take agency self-descriptions at face value (Engstrom et al., 2020, pp. 16, 94), PAIM builds its inclusion rule from the shared inference clause of **Regulation (EU) 2024/1689 (AI Act)** Article 3(1) and the revised **OECD Recommendation on Artificial Intelligence** (OECD/LEGAL/0449; OECD, 2024a).

Both international frameworks and their explanatory texts — Recital 12 of the AI Act, the European Commission's 2025 Guidelines (`C(2025) 5053 final`), and the OECD's 2024 *Explanatory Memorandum on the Updated OECD Definition of an AI System* (OECD, 2024b, pp. 6, 8) — identify two routes to inference: (a) machine learning from data, and (b) logic- and knowledge-based reasoning over human-encoded representations. **PAIM deliberately narrows its count to the first route: systems that have learned from data how to produce their outputs**, together with supervised predictive statistical models that score individual cases.

A clause-by-clause audit against the OECD (2024b) Explanatory Memorandum confirmed that the memorandum explicitly anticipates context-specific narrowing: *"when applied in practice, additional criteria may be needed to narrow or otherwise tailor the definition when used in a specific context"* (OECD, 2024b, p. 9), and users *"are encouraged to exercise judgement on its relevant scope"* (p. 6). That permission supports narrowing as a methodological practice, though the specific boundary chosen remains PAIM's own analytical choice. Notably, the UK National Audit Office (NAO, 2024, p. 47) drew a closely parallel line for its central-government count, defining AI as systems that learn from data rather than being explicitly programmed while excluding simple rules-based automation and default embedded AI.

### 2.2 Operational Clauses and Clause-by-Clause OECD Cross-Check

PAIM operationalises inclusion through five ordered clauses (`B-I1` and `B-E0` to `B-E3`) applied strictly to documented source text (Table 2.1). **Precedence is fixed:** `B-I1` overrides every exclusion, so any learned component that shapes the tool's output brings the tool into scope regardless of surrounding rule-based workflows; `B-E0` applies only when doubt remains about whether the tool infers; and within exclusions the first matching clause is recorded.

| Clause | Result | Operational rule | Alignment with OECD (2024b) Explanatory Memorandum |
|---|---|---|---|
| **B-I1** | **In** | At least one output-shaping component uses machine learning (supervised, unsupervised, self-supervised, reinforcement, or deep learning, including generative AI) or a supervised predictive statistical model scoring individual cases (e.g. logistic or spatial regression estimating risk or value). | **Agrees on machine learning** (p. 8). **Supports counting statistical models** (p. 8 lists statistical models among AI models), though the memorandum draws no line between case scoring and aggregate forecasting — that boundary rests on PAIM's narrow reading of Commission Guidelines para. 42. |
| **B-E0** | **Out, thin record** | Source fails to establish whether the tool infers or only executes human-written rules, or makes conflicting technique claims. Split into *AI-claimed thin records* and *unclaimed leads*. | **No bearing:** OECD defines systems rather than incomplete public disclosures. Mirrors empirical classification limits found in Australian ADM mapping (Bello y Villarino et al., 2025). |
| **B-E1** | **Out** | Runs solely on rules, formulas, or equations specified by people, including expert systems and rules engines (whatever the engine is called). | **Explicit tension:** OECD counts knowledge-based systems with human-generated representations (p. 8) and human-specified rule objectives (p. 7), though without a bright-line test separating them from conventional software. |
| **B-E2** | **Out** | Basic data processing, descriptive statistics, visualisation, or fixed-rule process automation only. | **Small tension:** OECD states no explicit exclusion; this clause derives from EU AI Act Recital 12 and Commission Guidelines paras. 46–47. |
| **B-E3** | **Out** | Established statistical or optimisation methods outside `B-I1`, or simple predictions a basic statistical rule could match — naming four groups: psychometric calibration, expert-authored trees with adjusted weightings, aggregate micro-simulations, and theory-fixed physical/analytic models with fitted parameters. | **Explicit tension:** OECD includes goal-driven optimisation, modelling/simulation (p. 9), and manually built decision trees (p. 8). Exclusions here follow Commission Guidelines paras. 42, 43, and 49, except where `B-I1` overrides them. |

*Table 2.1. PAIM's five operational inclusion clauses and their clause-by-clause audit against the OECD (2024b) Explanatory Memorandum.*

### 2.3 Boundary Trade-Offs, Unit of Count, and the Census-Date Rule (`T1`)

Four operational rules govern edge cases and ensure cross-study comparability:

- **Reconstructability of broader definitions:** Because academic and policy communities disagree over both deterministic rules engines (Bello y Villarino et al., 2025; Daly, 2023; Bezerra et al., 2024) and conventional predictive regressions (counted as learning by Straub et al., 2023 and Veale & Brass, 2019, but excluded by Coglianese & Ben Dor, 2021 and read as excluded under the EU Guidelines by Peljto et al., 2026), PAIM codes `technique_family` and four non-exclusive operational use facts — `party`, `public`, `internal`, and `aggregate` — across **all 162 records**, including excluded tools. Readers wishing to reconstruct a broader OECD, EU AI Act, or automated decision-making count can add excluded rules engines (`B-E1`, 32 records) or established methods (`B-E3`, 12 records) directly from `atrs_core_facts_162.csv`.
- **Precision on `party`:** The operational use variable `party` records whether a tool is used in handling the case of an identified party known to the public body. Crucially, an identified party includes **individuals, households, organisations, premises, and places** — it is not restricted strictly to *"affects an individual"*.
- **Unit of count, general assistants, and embedded commercial AI:** One analytical row represents one public body's deployment of one tool, paired with a normalised product identifier so both deployments and shared products can be counted. Two ATRS records describe two distinct tools each (`hampshire-and-thames-valley-police-darat` and `whitemail-insights-and-vulnerability-scanner`), so the **162** ATRS records represent **164** tools (with identical core-fact values within each paired record). General-purpose assistants (such as Microsoft Copilot) are recorded once per deploying body rather than enumerated per ad hoc staff use. Following the US Advancing American AI Act §7223 and NAO (2024, p. 47) — and departing explicitly from EU AI Act Recital 12 — AI options embedded inside ordinary commercial products sold for another primary purpose are excluded when used as supplied without the body's own configuration or training set-up (excluding **3** ATRS tools: two NICE literature classifiers inside EPPI R5 and the Care Quality Commission's Relativity Active Learning utility).
- **Census-date rule (`T1`, 13 December 2026):** A qualifying tool counts in a snapshot's active headline total only if it is in **pilot, beta, or production** on the snapshot census date (following ATRS mandatory scope policy; Government Digital Service, 2024). Planned, pre-deployment, and retired tools remain in the dataset outside active counts. Crucially, where a record itself specifies a pilot or beta end date that has, or may have, passed by the census date without subsequent evidence of active operation, the tool is marked `stage_unverified` and held outside the lower active count. Thin records are likewise split into *AI-claimed thin records* (which enter the upper bound of the census-date range if active) and *unclaimed leads* (which remain outside the range until follow-up establishes technique).

---

## 3. International Register Schema Audit

Before designing PAIM's own coding instrument, the project conducted a deterministic, field-by-field audit of **456** fields across **9** published schema versions of **5** international public-sector registers (`schema_comparison_summary.csv`): the UK ATRS (`v1.1`: 37 fields; `v2.1`: 49; `v3.0`: 65; `v4.0`: 82, including 26 optional dataset-card fields), the US Federal AI Use Case Inventory (`2024`: 47; `2025`: 36, two added centrally), the Dutch Algorithm Register (`1.0.0`: 32), the Eurocities Algorithmic Transparency Standard (`0.3.1` beta: 49), and the EU Public Sector Tech Watch dataset (`September 2026`: 59). Every field was extracted programmatically from SHA-256 archived schema specifications and mapped to **54** analytical topics.

![Figure 1: What five registers ask about a tool](../charts/5-schema-gap.svg)
*Figure 1. Structural comparison of current versions of five international public-sector algorithmic and AI registers (`5-schema-gap.svg`; source: `numbers.json`: `schemas`, covering 456 fields across 9 schema versions).*

### 3.1 Universal Core vs. Structural Evidence Blind Spot

All five current schemas converge on only **five** baseline topics: the tool's **name**, **responsible body**, **purpose**, **expected benefit**, and **deployment stage** (Figure 1). Beyond that minimal core, schemas diverge sharply — and **all five current schemas fail to ask four critical questions**:

1. **No schema asks for a measured real-world effect**, its magnitude, or a comparison against another way of performing the task. Benefits are solicited purely as *expected* or *intended* improvements (the EU dataset provides 18 tick-boxes for expected service improvements; the Dutch guide explicitly prompts for impact *"if it works as it should"*).
2. **No schema asks who evaluated real-world impact, by what evaluation design, or where the evaluation report can be read.** Where ATRS v4.0 asks about model performance (field 2.4.2.7), it frames the prompt around pre-deployment readiness — and permits bodies using off-the-shelf models without local training or testing to leave Sections 2.4.2 and 2.4.3 entirely blank.
3. **No schema asks what the tool cost** to buy, build, or operate.
4. **No schema asks whether the entry is a general assistant or AI embedded inside an ordinary commercial product.**

### 3.2 Schema Instability and Operationalisation Deficit

Tracking version changes exposes a further structural risk for secondary researchers: official registers frequently remove accountability fields between editions. Between 2024 and 2025, the US Federal AI Inventory shrank from **47** to **36** fields to reduce reporting burden, removing direct questions on real-world operational testing, commercial off-the-shelf status, group disparities, and opt-out rights, while recasting independent *evaluation* as an internal *review*. Similarly, the Dutch register dropped its structured self-learning field in version `1.0.0`, pushing technique disclosure into free text. While the UK ATRS expanded technical documentation from 37 fields (`v1.1`) to 82 (`v4.0`), it dropped ten metadata and date fields from the template body in `v4.0`.

Finally, testing the five current schemas against the **16** structured facts required to apply PAIM's adopted AI definition reveals a major operationalisation gap: Eurocities asks outright (closed list or dedicated free-text field) for only **6 of 16**, the UK ATRS v4.0 for **5**, the Dutch register and EU dataset for **3** each, and the US 2025 form for **1**. **Seven of the 16** required facts — including distinguishing case-scoring predictive regressions from other statistics, internal vs. aggregate use, embedded off-the-shelf status, general-assistant status, and cross-body product identifiers — are asked outright by **no** current register. Because this audit examines formal schemas rather than field completion quality (and rests on a single reader's topic mapping), actual disclosure in completed entries is typically thinner still.

---

## 4. The Evidence Grading Framework (Evidence Scale v2)

To address the structural evidence gap documented in Section 3 without collapsing technical validation and causal impact evaluation into a single ambiguous score, PAIM adopts **Evidence Scale v2** (locked on 27 December 2026). The framework draws on HM Treasury and the Evaluation Task Force's *Magenta Book* and *Guidance on the Impact Evaluation of AI Interventions* (HM Treasury & Evaluation Task Force, 2026a, 2026b), the What Works Centre for Local Economic Growth's (2016) guide to the **Maryland Scientific Methods Scale (SMS)** (originally Sherman et al., 1998), Nesta's Standards of Evidence (Puttick & Ludlow, 2013), and the OECD's separation of model, workflow, service, and public-value indicators so teams *"do not mistake technical performance for real-world impact"* (OECD, 2026, p. 33).

### 4.1 Record Facts Item by Item; Compute Grades by Rule

Nothing in PAIM is graded subjectively at the tool level. Coders extract structured evidence items (`atrs_evidence_items.csv`), where **one row equals one study and one measured outcome** (technical tests are consolidated to one row per tester type so differences in how coders split multiple metrics do not distort inter-coder agreement). Six explicit coding rules (`E1`–`E6`) discipline extraction:

- **E1 (Stated comparison and obtained result):** A comparative evaluation requires an explicit comparison stated in the text (a named comparator group, prior process, or before/after values) and a result **already obtained** in operational use or a trial. Forecasts, business-case estimates, and savings calculated without baseline comparisons are excluded as claimed benefits. Because records sometimes assert comparative outcomes without identifying the study, `study_named` (`yes`/`no`) is coded separately on every evaluation row.
- **E2 (Output-correctness figures):** A quantitative technical-test figure must measure how often or how closely outputs are correct (e.g. precision, recall, F1, error rate); user satisfaction shares and raw task completion rates do not qualify as technical figures.
- **E3 (Live-use reference vs. monitoring):** Live operational checks (`in_use`) qualify only when real-service outputs are tested against a reference, ground truth, or stated standard. Routine operational monitoring for faults, uptime, or data drift yields no item. Underlying-model benchmarks and general vendor claims likewise yield no item.
- **E4 (Measurement method):** `measured` requires a stated measurement method; anything resting on what users or staff report (including satisfaction ratings) is coded `self_reported`; neither is `not_stated` (or `na` where no result is reported).
- **E5 & E6 (Study isolation and tester identity):** Dates, testers, and publications never carry over across separate studies (`E5`); the tester (`independent`, `internal`, `vendor`, `not_stated`) is whoever ran the test, with contractor staff embedded inside a public body's team coded as `vendor` (`E6`).

### 4.2 Deterministic Rules C and A, plus Mandatory Display Safeguards

From the item rows, `adopted_scale.py` computes two orthogonal statements deterministically (Table 4.1): **Rule C** classifies what kind of evidence is disclosed, while **Rule A** scores the causal strength of comparative non-technical evaluations on the five-point Maryland Scientific Methods Scale.

| Rule C Class | Label | Deterministic condition from evidence items |
|---|---|---|
| **C1** | Comparative evaluation with a report named or linked | Comparative, before–after, or theory-based evaluation with `publication` = `named` or `linked` |
| **C2a** | Comparative evaluation, no report named | Comparative, before–after, or theory-based evaluation with `publication` = `none` |
| **C2b** | Evaluation from user feedback alone | Evaluation whose sole design is user feedback gathered by a stated activity (reporting an outcome beyond output quality) |
| **C3a** | Quantified technical performance in live use | No evaluation, and at least one technical test with a quantitative figure from live use (`in_use` or `both`) |
| **C3b** | Test on prepared cases, or described test | No evaluation, and any other completed technical test or gathered user feedback |
| **C4** | No completed test of the tool reported | No qualifying evidence item (includes ongoing tests, bare vendor mentions, and model benchmarks) |

*Table 4.1. Deterministic Rule C evidence classification (`adopted_scale.py`). Under Rule A (Maryland SMS), comparative evaluations of non-technical, non-self-reported outcomes are scored as: RCT = **Level 5**; quasi-random design = **Level 4**; difference-in-differences = **Level 3**; matched comparison or controlled before–after/interrupted time series = **Level 2**; unadjusted comparison, before–after, or interrupted time series = **Level 1**; theory-based, predicted-vs-actual, and self-reported outcomes = **Not scoreable**.*

Three reporting safeguards are binding across every PAIM output:

1. **Level 1 supports no causal conclusion:** Following the What Works Centre for Local Economic Growth (2016), **Level 3** is the minimum threshold that supports a causal inference; every Level 1 grade explicitly states that it does not support a causal conclusion.
2. **No evaluation count stands alone:** The total count of evaluations is always paired with how many name the study or activity behind the result (`study_named`), and every evaluation is displayed alongside its **direction of effect** (`favourable`, `mixed`, `null`, `unfavourable`, `not_reported`). Thus, a linked comparative evaluation demonstrating harm never receives an unqualified top badge.
3. **Grade the evidence, not the body:** Grades reflect what a body disclosed in its archived ATRS record as of 13 December 2026; external searches and right of reply in Snapshot `0.1` may move tools upward where additional public evaluations exist.

---

## 5. AI-Assisted Research Architecture, Cross-Family Validation, and Open-Data Limits

### 5.1 Deterministic Pipeline and "No Quote, No Code"

Recent methodological scholarship warns that unvalidated large language model (LLM) annotation produces unstable estimates, systematic misclassification bias, and invalid downstream inference (Reiss, 2023; Pangakis, Wolken & Fasching, 2023; Egami et al., 2023; Choi, 2024; Ludwig, Mullainathan & Rambachan, 2024; Barrie, Palmer & Spirling, 2024). PAIM mitigates these risks by constraining automated coding strictly to bounded, quote-anchored extraction inside a deterministic Python pipeline:

- **Deterministic ingestion, parsing, and grading:** Archival harvesting (SHA-256 hashed JSON files), template parsing across all four ATRS schemas, owner crosswalk matching, third-party supplier and procurement extraction, Rule A/C grading, statistical reliability computation, and chart generation are performed entirely by deterministic scripts. Any external researcher can independently reproduce the hashes, grades, Krippendorff's α, Gwet's AC1, and headline figures from the flat CSV tables using the standalone `verify_release.py` script (zero external dependencies beyond the Python standard library).
- **"No quote, no code":** Every coded core fact, evidence item, and parsed supplier value carries a verbatim quote and line range, verified when the release was built against the archived 13 December 2026 record text. That build-time check covered **962** core-fact quotes plus **10** explicitly justified rule-settled absences, all **180** evidence items, and all supplier passages. It reads the project's private archive of raw records, identified by SHA-256 digest, and is therefore not part of the public repository. The public `verify_release.py` works from the released files alone: it recomputes hashes, grades, agreement statistics, and headline counts, and does not re-check quotes against the raw records.

### 5.2 COPE-Compliant Disclosure of Automated Coding and Settlement

In accordance with emerging scholarly reporting norms and explicit disclosure requirements for proprietary language models (Palmer, Smith & Spirling, 2024), PAIM documents the exact model providers, versions, dates, tasks, blinding controls, and settlement limitations behind all coded figures:

- **First-pass coding:** Performed using **Anthropic Claude (Opus 5.6)** on **26 and 27 December 2026** across all 162 ATRS records for both Evidence Scale v2 items and Core Facts.
- **Independent blind second coding:** Performed using **Google Gemini 4 Neon** — on **26 December 2026** across all **162** records for Evidence Scale items (with the **126** records that played no part in drafting instructions analysed separately from the **36** development records, never pooled), and on **27 December 2026** across the **108** held-out records for Core Facts. Each model family coded blind from identical version-1 instructions without sight of the other family's output.
- **Core-facts coding provenance split:** Because **54** of the 162 records had been used during definition and instruction design, they were excluded from the blind core-facts comparison and remain **`single_coded`** (coded using Anthropic Claude Opus 5.6 only). Within those 54 records, **36** (`worked_test`) had their AI inclusion and census-date status settled earlier via a blind worked test; their remaining descriptive facts, and all facts for the remaining **18** records, rest on a single coding pass. Because the worked test purposively sampled borderline cases, the **108** `dual_coded_settled` records and **54** `single_coded` records are never pooled without reporting both subsets explicitly.
- **Hidden control texts:** Blind verification checks inserted stated texts and fabricated control records against unseen keys. On evidence coding, both **Anthropic Claude (Opus 5.6)** and **Google Gemini 4 Neon** scored **174 of 174** on stated texts and **11 of 12** on made-up records (both diverged from the original key on the same fabricated record, whose rule wording was subsequently settled on 27 December 2026 in line with both coders). On core facts, **Google Gemini 4 Neon** scored **120 of 120** on stated texts and **12 of 12** on made-up records (the first coding pass did not carry control texts; its format and quotes were verified identically).
- **Settlement limitation:** Disagreements between the two blind codings — **60 of 204** candidate evidence items and **38** facts across **31** core-fact tools — were settled on **27 December 2026** against the primary archived records with both codings in view (**20** core-fact differences settled to Google Gemini 4 Neon and **18** to Anthropic Claude). Crucially, **settlement was performed by the same automated model family as the first-pass coding**, and four evidence-scale clarifications (Version 2) were finalised after comparing the blind outputs and have not yet been re-tested blind on fresh records. Consequently, **every coded figure in `v0.1-alpha` is exploratory pending independent human validation.**

### 5.3 Cross-Family Agreement Results (Held-Out Records Only)

Following Krippendorff (2004) and Hayes and Krippendorff (2007), inter-family reliability is measured via nominal **Krippendorff's α** with 95% record-level percentile bootstrap intervals (2,000 draws), reported alongside **Gwet's AC1** (Gwet, 2008) to guard against the prevalence paradox when one category dominates (Figure 2; Table 5.1).

![Figure 2: Agreement between two model families, coding blind and apart](../charts/6-agreement.svg)
*Figure 2. Nominal Krippendorff's α and 95% bootstrap confidence intervals between Anthropic Claude (Opus 5.6) and Google Gemini 4 Neon coding blind and apart on held-out ATRS records (`6-agreement.svg`; source: `numbers.json`: `reliability`). Agreement between two model families is not human validation.*

| Coding set | Field | Units | Exact match | Krippendorff's α (95% CI) | Gwet's AC1 | Diagnostic note |
|---|---|---:|---:|---:|---:|---|
| **Evidence (`n = 126`)** | `has_evidence` | 126 | 96.8% (122/126) | **0.877** (0.742–0.973) | 0.957 | Passes V3 distinction gate |
| | `rule_c` (class C1–C4) | 126 | 94.4% (119/126) | **0.871** (0.765–0.955) | 0.939 | Untested under V3 (rare classes < 20) |
| | `items` (count per record) | 126 | 89.7% (113/126) | **0.811** (0.711–0.901) | 0.874 | Strong record-level consistency |
| | `evaluation` (yes/no) | 126 | 97.6% (123/126) | **0.788** (0.477–1.000) | 0.973 | Rare category (9 units); wide CI |
| | `level` (Rule A SMS) | 126 | 98.4% (124/126) | **0.793** (0.320–1.000) | 0.983 | Rare category; wide CI |
| | `figure` (all test items) | 124 | 91.9% (114/124) | **0.834** (0.743–0.920) | 0.894 | Paired items: α = 1.000 (114/114) |
| | `tester` (all items) | 146 | 86.3% (126/146) | **0.790** (0.706–0.869) | 0.836 | Paired items: α = 0.914 |
| | `setting` (all test items) | 124 | 78.2% (97/124) | **0.657** (0.546–0.766) | 0.741 | Weaker; clarified in v2 (`test_cases`) |
| | `measurement` (all items) | 146 | 80.8% (118/146) | **0.616** (0.511–0.721) | 0.770 | Weaker; clarified in v2 (`na` rule) |
| **Core facts (`n = 108`)** | `result` (in/out/thin) | 108 | 98.1% (106/108) | **0.956** (0.891–1.000) | 0.977 | Untested under V3 (`thin` < 20) |
| | `clause` | 108 | 98.1% (106/108) | **0.958** (0.886–1.000) | 0.980 | Very high clause stability |
| | `technique_family` | 108 | 97.2% (105/108) | **0.960** (0.909–1.000) | 0.966 | Untested under V3 (`not_stated` < 20) |
| | `counted_t1` | 108 | 97.2% (105/108) | **0.942** (0.865–1.000) | 0.947 | Passes V3 distinction gate |
| | `body_ai_claim` | 108 | 99.1% (107/108) | **0.981** (0.936–1.000) | 0.982 | High explicit-label agreement |
| | `internal` | 108 | 99.1% (107/108) | **0.971** (0.903–1.000) | 0.986 | Passes V3 distinction gate |
| | `public` | 108 | 95.4% (103/108) | **0.903** (0.813–0.980) | 0.911 | Passes V3 distinction gate |
| | `party` | 108 | 94.4% (102/108) | **0.888** (0.793–0.963) | 0.890 | Passes V3 distinction gate |
| | `aggregate` | 108 | 100.0% (108/108) | **1.000** (1.000–1.000) | 1.000 | Untested under V3 (`yes` = 6 < 20) |
| | `own_setup` / `embedded` / `stage_in_text` | 108 / 85 / 108 | 91.7% / 96.5% / 91.7% | **0.790 / 0.769 / 0.758** | 0.904 / 0.962 / 0.906 | Weaker auxiliary fields |
| | *`components` (withheld)* | *108* | *63.9% (69/108)* | ***0.508** (0.390–0.618)* | *0.589* | *Excluded from reporting* |

*Table 5.1. Cross-family blind agreement on held-out ATRS records (`numbers.json`: `reliability`; `inter_family_agreement.csv`). Development records (36 for evidence; 54 for core facts) are never pooled with held-out samples.*

Two diagnostic insights stand out. First, **record-level derived classifications are markedly more reliable than granular item splits**: while coders occasionally disagreed on whether to create a separate item row (13 unpaired items among 146 candidate rows), on the **133** paired evidence items inter-family α reached **1.000** for `design`, `figure`, and `publication`, **0.971** for `kind` and `outcome`, and **0.959** for `direction_of_effect`. Second, **raw component counts failed reliability** (`α = 0.508`, exact match 63.9%) because coders partitioned multi-stage pipelines differently; PAIM therefore withholds raw component counts from all published analyses while retaining component-level technique facts (`α = 0.960` over 212 paired components) to drive deterministic inclusion.

### 5.4 Draft Validation Protocol and Lifting the Exploratory Label

As Barrie, Palaiologou, and Törnberg (2024, pp. 1, 4) emphasise, consistency across model runs or families is *"a necessary but not sufficient condition for both accuracy and reproducibility"* because *"a highly stable classifier can still be wrong"*. Valid downstream inference requires pairing automated coding with a probability-sampled human gold standard and statistical error correction such as design-based supervised learning or prediction-powered inference (Egami et al., 2023; Angelopoulos et al., 2023; TeBlunthuis, Hase & Chan, 2024).

Ahead of Snapshot `0.1`, PAIM has drafted a pre-registration validation protocol recommending **distinction-level conservative gating (Option V3)**: testing every reported category against the rest, requiring nominal α ≥ 0.800, a conservative lower bound (minimum of bootstrap CI and exact Clopper–Pearson lowest-case bound) ≥ 0.667, and at least **20** units per reported category — reporting rare categories below 20 units (such as the 11 ATRS evaluations) transparently as quote-verified lists rather than unstable shares. On the held-out ATRS data, **five of ten** primary distinctions already pass V3 (`has_evidence`, `counted_t1`, `party`, `public`, `internal`), while five remain untested under V3 solely for want of 20 units in a rare category (`result`, `technique_family`, `rule_c`, `evaluation`, `aggregate`).

Lifting the **exploratory** label occurs field by field only once two blind human coders annotate a probability sample with recorded selection probabilities and both human–human α and model–human α meet the thresholds while the design-corrected share achieves a 95% half-width within 0.05 (or one-third of small shares). Power calculations show that achieving 80% probability of passing all conditions requires **95 to 130** human-coded tools for common binary fields (≥20% prevalence) at true α = 0.90 (**220 to 305** at α = 0.85), and **240 to 360** tools (two-part stratified, **390 to 590** at α = 0.85) for rare categories (5%–10%) in a 3,200-tool frame — supplemented by an **80-tool** independent evidence-recall audit (Wilson 95% half-width of 6.7 percentage points at a 10% miss rate).

### 5.5 Why Open Data Alone Fails: Evidence from the Non-ATRS Pilot

To test whether public procurement feeds and council committee papers can substitute for official registers outside the ATRS, PAIM ran a calibration pilot on **24** non-ATRS records — **12** UK central/devolved procurement notices from Contracts Finder and Find a Tender plus **12** randomly drawn principal council papers — coded twice blind within one model family as a development diagnostic (explicitly ineligible for publication gates).

| Source kind | Records | Thin (coded: A/B) | Thin (def. test: A/B) | In (coded: A/B) | In (def. test: A/B) | Undet. (coded: A/B) | Undet. (def. test: A/B) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Procurement notices | 12 | 11 / 11 | 11 / 10 | 0 / 0 | 0 / 0 | 9 / 9 | 9 / 9 |
| Council papers | 12 | 8 / 8 | 6 / 5 | 2 / 2 | 4 / 5 | 6 / 7 | 4 / 4 |
| **All pilot records** | **24** | **19 / 19** | **17 / 15** | **2 / 2** | **4 / 5** | **15 / 16** | **13 / 13** |

*Table 5.2. Non-ATRS thin-record calibration pilot (`numbers.json`: `pilot_outside_the_atrs`). Coded twice within one model family for development calibration; not a population estimate.*

The result is unambiguous (Table 5.2). **Nineteen of 24** records were thin as coded (**11 of 12** procurement notices and **8 of 12** council papers), and **15 to 17** remained thin even under the definition's broader working test inferring learning from free-text generation or speech transcription. **Zero** procurement notices could be placed in scope on either test (**9 of 12** remained undetermined, several consisting of a single line such as *"Cloud Support"*), while council papers documented deployment stage and purpose reliably but rarely disclosed underlying technique. Moreover, four of 14 sampled council websites blocked automated retrieval with HTTP 403 errors. The operational takeaway directly shapes Snapshot `0.1`: **open procurement notices are discovery leads, not codable technical records.** Structured Freedom of Information requests targeting technique, active deployment dates, and configuration are therefore indispensable to distinguish genuine AI adoption from disclosure noise.

---

## 6. Exploratory Findings from the UK ATRS (Snapshot of 13 December 2026)

This section applies PAIM's deterministic parser, body-frame crosswalk, adopted AI definition, Evidence Scale v2, and supplier rules to all **162** UK ATRS records archived on **13 December 2026**. All parser, crosswalk, and supplier statistics are deterministic; all core-fact and evidence-grade figures are **exploratory** and **pre-right-of-reply**.

### 6.1 Register Data Quality, Owner Mismatches, and Core Executive Coverage

Empirical auditing of the official GOV.UK ATRS dataset exposes material structural and metadata inconsistencies that must be reconciled before secondary statistical use (Figure 3).

![Figure 3: Owner in the ATRS metadata, against the owner in the record](../charts/1-owner-audit.svg)
*Figure 3. Reconciliation of GOV.UK ATRS metadata organisation tags against owning organisations stated in field 1.1, and template-version distribution (`1-owner-audit.svg`; source: `numbers.json`: `atrs_audit`).*

- **Template and version-label drift:** The **162** records span four distinct ATRS template versions (`v1.1`: **7**; `v2.1`: **4**; `v3.0`: **89**; `v4.0`: **62**) carrying **8** inconsistent version label strings (`v3.0`: 66; `v4.0`: 59; `3.0`: 14; `v3`: 8; `v1.1`: 7; `v2.1`: 4; `4`: 2; `4.0`: 2). One record labelled `v4.0` (*The Crown Prosecution Service: Correspondence Drafting Tool*) actually follows the `v3.0` structure, and **12** records exhibit formatting flags such as raw Markdown or plain-text headings.
- **Field completeness:** Deterministic parsing extracted **7,947** mapped field rows, **1** unattached text line (*Dorset Council: Formulate for Adult Social Care*), and **363** absent expected template slots across **50** records: **198** due to entire omitted sections (`section_absent`, concentrated in `v4.0` records omitting Sections 2.4.2 and 2.4.3 for off-the-shelf models), **140** due to omitted supplier fields where third-party involvement was answered *"No"* (`no_supplier`), and **25** where expected headings were absent without explanation (`no_heading_in_source`).
- **Metadata vs. actual owner divergence:** GOV.UK tags the 162 records under **37** metadata organisations. Comparing each metadata tag against the owning organisation named in field 1.1 reveals that only **72 of 162** records (**44.4%**) match directly. Another **51** reflect parent–child relationships (typically agencies or arm's-length bodies published under a sponsoring department), **13** reflect machinery-of-government successor links (such as reorganisations involving the former Department for Science, Innovation and Technology and the Department for Business and Trade), **13** match organisations outside GOV.UK's central directory (principally local councils), **3** are minor spelling variants (`near_match`), **2** are unverified non-GOV.UK entities, and **8** name a genuinely different organisation — including two Newcastle City Council tools and a Social Care Wales chatbot published under central-department metadata.
- **Crosswalk to the PAIM body frame:** Reconciling field 1.1 against `bodies.csv` maps **152 of 162** records (**93.8%**) to **65** listed register bodies: **101** records belong to `core_executive`, **23** to `exec_ndpb_clean`, **12** to `principal_council`, and **16** to `out_of_scope` bodies (primarily health regulators and NHS entities such as NICE, CQC, HRA, and NHS England), leaving **10** unjoined (**7** `unresolved` and **3** `not_in_lists`, including NHS Blood and Transplant and NHS Business Services Authority). Within the Snapshot `0.1` core-executive perimeter, only **31 of 119** bodies (**26.1%**) own at least one ATRS record — confirming that even within central government, the register reflects uneven institutional disclosure rather than comprehensive coverage.

### 6.2 AI Qualification, Technique Composition, and the Generative AI Census-Date Gap

Applying PAIM's adopted AI definition and census-date rule (`T1`, 13 December 2026) demonstrates why raw ATRS record totals cannot be treated as counts of active government AI (Table 6.1; Figure 4).

| Indicator | All 162 records | Dual-coded, settled (108) | Single-coded (54)* |
|---|---:|---:|---:|
| **Inclusion: In (`B-I1`)** | **111** (68.5%) | 76 | 35 |
| **Inclusion: Out** (`B-E1`: 32; `B-E3`: 12; commercial as supplied: 3) | **47** | 29 | 18 |
| **Inclusion: Thin (`B-E0`)** (AI-claimed: 2; unclaimed lead: 2) | **4** | 3 | 1 |
| **Active on census date (`T1`, 13 Dec 2026)** | **86** (range 86–87) | 64 | 22 |
| **Technique family:** Generative AI | **56** | 38 | 18 |
| · Other machine learning | **51** | 37 | 14 |
| · Predictive statistics | **8** | 5 | 3 |
| · Rules or other | **43** | 25 | 18 |
| · Technique not stated | **4** | 3 | 1 |
| **Operational use:** `internal` (used by staff) | **133** | 87 | 46 |
| · `party` (case of an identified party known to body) | **87** | 55 | 32 |
| · `public` (used by, or released to, the public) | **70** | 48 | 22 |
| · `aggregate` (totals only, never a single case) | **11** | 6 | 5 |

*Table 6.1. Exploratory core-fact distribution across all 162 UK ATRS records (164 tools), preserving coding provenance (`numbers.json`: `core_facts`). \*Of the 54 single-coded records, 36 (`worked_test`) had inclusion and census-date status previously settled in an earlier blind worked test; because that sample selected borderline cases first, subset shares are not expected to match.*

![Figure 4: Technique family, inclusion and the census date](../charts/2-ai-and-census-date.svg)
*Figure 4. Technique family, AI inclusion status, and active share on the 13 December 2026 census date (`2-ai-and-census-date.svg`; source: `numbers.json`: `core_facts`). Exploratory: no coded value has been validated by people.*

Three empirical patterns emerge from the exploratory core-facts dataset:

1. **Nearly one-third of ATRS records are not AI under PAIM's rule.** Of **162** records, **111** (**68.5%**) qualify under `B-I1`, while **47** fall outside (**32** deterministic rules engines or calculators under `B-E1`, **12** established statistical/analytic methods under `B-E3`, and **3** embedded commercial AI utilities used as supplied) and **4** are thin (`B-E0`: two AI-claimed records — *Barnet Council: Ami Chatbot* and *ICO: Chatbot* — and two unclaimed leads — *Care Quality Commission: Risk Categorisation* and *NHSBSA: Residency Checker*). That **43** records use rules or conventional non-learned logic reflects the ATRS's intentionally broad algorithmic scope rather than reporting error, but it means unscreened ATRS totals substantially overstate machine-learning adoption.
2. **A 19.9 percentage point census-date gap separates generative AI from other machine learning.** Of the **111** qualifying AI records, **25** do not count as active on 13 December 2026: **9** are in pre-deployment, **4** are retired, and **12** are pilots or betas whose stated term has, or may have, expired without evidence of continued live use (`stage_unverified`). Adding the single active AI-claimed thin record (*ICO: Chatbot*) gives an active census-date range of **86 to 87** records. Disaggregating by technique reveals a striking divergence: **generative AI** is the largest qualifying AI category (**56** records, 100% qualifying), yet only **38 of 56** (**67.9%**) count on the census date — compared with **43 of 49** (**87.8%**) for **other machine learning** and **5 of 6** (**83.3%**) for qualifying **predictive statistics**. Generative AI thus displays a **19.9 percentage point** lower active share than other machine learning and accounts for **18 of the 25** (**72.0%**) qualifying AI records excluded at the census date (**7** pre-deployment, **1** retired, and **10** expired or unverified-term pilots). Much of the visible generative AI wave in the UK register consists of time-bounded pilots whose continuation into routine service remains undocumented.
3. **Different AI families serve distinct operational footprints.** Among the **111** qualifying AI tools, **93** are used internally by staff (**73** active), **58** handle cases of known parties — spanning individuals, households, organisations, premises, and places (**43** active) — **39** are public-facing (**31** active), and **6** produce aggregate outputs only (**4** active). Cross-tabulating by technique shows a clear functional split: generative AI tools are concentrated in internal staff assistance (`internal`: **44 of 56**) and public interaction (`public`: **21 of 56**; `party`: **21 of 56**), whereas other machine learning (`party`: **31 of 49**) and qualifying predictive statistics (`party`: **6 of 6**) are more heavily concentrated in case-level scoring, triage, or risk assessment of identified parties.

### 6.3 Evidence Grades, Causal Strength, and the Stakes–Evidence Gap

Coding all **162** ATRS records blind across two model families under Evidence Scale v2 yields **180** canonical evidence items: **14** evaluation rows (across **13** distinct studies), **15** user-feedback rows, and **151** technical-test rows (Figure 5; Table 6.2).

![Figure 5: Evidence reported in the records](../charts/3-evidence-classes.svg)
*Figure 5. Distribution of Rule C evidence classes (with study-named sub-counts) and direction of effect across evaluation outcomes (`3-evidence-classes.svg`; source: `numbers.json`: `evidence`). All 10 comparative evaluations sit at Maryland SMS Level 1; 0 sit above Level 1.*

| Sub-group | Records | C1 (Report) | C2a (No report) | C2b (Feedback) | C3a (Live fig.) | C3b (Prepared) | C4 (No test) | Eval. (named) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **All ATRS records** | **162** | **1** | **9** | **1** | **7** | **118** | **26** | **11 (5)** |
| *By AI inclusion:* In (`B-I1`) | 111 | 1 | 8 | 1 | 7 | 76 | 18 | 10 (5) |
| · Out | 47 | 0 | 1 | 0 | 0 | 38 | 8 | 1 (0) |
| · Thin (`B-E0`) | 4 | 0 | 0 | 0 | 0 | 4 | 0 | 0 (0) |
| *By technique (all):* Generative AI | 56 | 0 | 6 | 1 | 1 | 39 | 9 | 7 (4) |
| · Other machine learning | 51 | 1 | 2 | 0 | 5 | 34 | 9 | 3 (1) |
| · Predictive statistics | 8 | 0 | 0 | 0 | 1 | 5 | 2 | 0 (0) |
| · Rules or other | 43 | 0 | 1 | 0 | 0 | 36 | 6 | 1 (0) |
| · Not stated | 4 | 0 | 0 | 0 | 0 | 4 | 0 | 0 (0) |
| *By census date (`T1`):* Counted (`yes`) | 86 | 1 | 6 | 1 | 5 | 61 | 12 | 8 (3) |
| · Not counted (`no`) | 76 | 0 | 3 | 0 | 2 | 57 | 14 | 3 (2) |

*Table 6.2. Exploratory Rule C evidence distribution across all 162 ATRS records, cross-tabulated by inclusion, technique family, and census-date status (`numbers.json`: `evidence`).*

Four headline findings define the empirical evidence landscape:

1. **Eleven evaluations, five naming their study, and zero above Maryland SMS Level 1.** Across all **162** records, **11** report an evaluation, of which **5** name the study or activity behind the result (**1** C1, **9** C2a [3 naming a study], and **1** C2b [naming its study]). Of the **10** comparative evaluations eligible for Rule A scoring, **all 10 sit at Maryland SMS Level 1** (unadjusted before–after or simple comparison without controls), and **0 sit above Level 1**. Under the What Works standard (minimum Level 3), **no published ATRS record currently discloses evaluation evidence strong enough to support a causal conclusion.** Meanwhile, **118** records (72.8% of the register) sit at C3b (prepared-case or described technical testing without quantified live performance), **26** (16.0%) sit at C4 (no completed test of the tool reported), and **7** sit at C3a (quantified technical performance in live use).
2. **Sharp reporting asymmetry between named and unnamed evaluations.** Across the **14** evaluation outcomes (**8** efficiency, **3** service, **3** user experience), **10** are favourable, **2** mixed, **0** null, **1** unfavourable, and **1** not reported. Crucially, **all 7 outcomes from records that name no study are reported as favourable** (7 favourable, 0 mixed, 0 unfavourable, 0 not reported), whereas the **7 outcomes from records that name a study** display realistic empirical variation (**3** favourable, **2** mixed, **1** unfavourable, **1** not reported). The sole C1 record with a linked evaluation report — *DWP: Universal Credit Advances Model* — reports an **unfavourable** service outcome (a median payment delay one day longer than automatically approved advances), illustrating why PAIM pairs every grade with direction of effect.
3. **Technical quantification in live use and independent testing remain rare.** Across all **180** evidence items, **50** technical tests report a quantitative performance figure, yet only **9** rest at least in part on live operational use, while **7** omit the test setting altogether. Only **4** of 162 records report any test conducted by an independent external party (*DSIT: GOV.UK One Login Liveness and Likeness Checks*, *Public Sector Fraud Authority: Fraud Risk Assessment Accelerator*, *UK Export Finance: PRISM Portfolio Risk Simulation Model*, and *Valuation Office Agency: Automated Valuation Model*).
4. **High case-handling exposure coexists with thin public evidence.** Following PAIM's validation rule for rare categories, Table 6.3 lists all **11** evaluated records individually. Cross-tabulating operational exposure (`party = yes`) against evidence among the **111** qualifying AI tools (`atrs_core_facts_162.csv` joined with `atrs_evidence_grades.csv`) shows that **58** qualifying AI tools (**43** active on the census date) handle cases of identified parties. Of those **58**, only **3** report any evaluation (all active: one C1 unfavourable and two C2a, only one naming a study), **5** reach C3a (**3** active), **38** sit at C3b (**29** active), and **12** sit at C4 (**8** active case-handling AI tools disclose no completed test of the tool).

| Tool (ATRS record) | Reconciled owner | AI / Family | Active (`T1`) | `party` | Class | SMS Level | Study named | Reported outcome(s) & direction |
|---|---|---|---:|---:|---|---:|---|---|
| DWP: Universal Credit Advances Model | Dept. for Work and Pensions | In / Other ML | Yes | Yes | **C1** | 1 | Yes | Service: **unfavourable** |
| DBS: Barring Referral AI Summary Tool | Disclosure & Barring Service | In / GenAI | Yes | Yes | **C2a** | 1 | Yes | Efficiency: favourable; User exp.: **not reported** |
| DSIT: Consult | DCMS (DSIT successor)* | In / GenAI | No | No | **C2a** | 1 | Yes | Efficiency: favourable |
| DSIT: GOV.UK Chat | DCMS (DSIT successor)* | In / GenAI | No | No | **C2a** | 1 | Yes | Efficiency: **mixed**; User exp.: **mixed** |
| DVLA: Contact Centre Natural Language IVR | DVLA | In / GenAI | Yes | No | **C2a** | 1 | No | Efficiency: favourable; User exp.: favourable |
| Environment Agency: Hello Lamp Post | Environment Agency | In / GenAI | Yes | No | **C2a** | 1 | No | Service: favourable |
| HRA: Proportionate Review Toolkit | Health Research Authority | Out / Rules | No | No | **C2a** | 1 | No | Service: favourable |
| HMRC: Logo Detection & Classification (LDK) | HM Revenue & Customs | In / Other ML | Yes | Yes | **C2a** | 1 | No | Efficiency: favourable |
| NICE: NORMA Recommendation Matching | NICE | In / Other ML | Yes | No | **C2a** | 1 | No | Efficiency: favourable |
| STA: LLM KS2 Writing Sample Generator | Standards & Testing Agency | In / GenAI | Yes | No | **C2a** | 1 | No | Efficiency: favourable |
| Cabinet Office: Assist | Cabinet Office | In / GenAI | Yes | No | **C2b** | —† | Yes | Efficiency: favourable (self-reported) |

*Table 6.3. Complete list of the 11 UK ATRS records reporting a completed evaluation (`atrs_evidence_grades.csv` & `atrs_core_facts_162.csv`; exploratory, pre-right-of-reply). \*Published under DSIT metadata and mapped via machinery-of-government successor crosswalk to `PAIM-B-0004` (Department for Digital, Culture, Media and Sport). †Self-reported user-feedback evaluations are not scoreable under Rule A.*

### 6.4 Make-or-Buy, Supplier Reliance, and Procurement Routes

Managing digital dependencies is a central concern for public-sector digital capacity. PAIM extracts third-party involvement, named suppliers, and procurement routes deterministically by rule from parsed ATRS fields (`atrs_suppliers_162.csv`; Figure 6).

![Figure 6: Third-party involvement and named suppliers](../charts/4-make-or-buy.svg)
*Figure 6. Third-party vs. in-house development and most frequently named suppliers across UK ATRS records (`4-make-or-buy.svg`; source: `numbers.json`: `suppliers`). Read deterministically from parsed record fields.*

- **Consistent ~60% third-party reliance across subsets:** Across all **162** records, **98** (**60.5%**) involve third parties, **62** are built in-house, and **2** are conflicting (where field 1.4 answers *"No"* while naming a supplier — *HMT: Modelling Policy Engine* naming PolicyEngine, and *Standards and Testing Agency: LLM KS2 Writing Sample Generator* naming OpenAI). Reliance is virtually identical among the **111** qualifying AI tools (**68** third-party, **61.3%**; **41** in-house; **2** conflicting), slightly lower among the **86** active census-date AI tools (**50** third-party, **58.1%**; **34** in-house; **2** conflicting), and slightly higher across both **generative AI** (**35 of 56**, **62.5%**; **20** in-house; **1** conflicting) and qualifying **other machine learning** (**31 of 49**, **63.3%**; **17** in-house; **1** conflicting).
- **Wide tail with recurring cloud, consultancy, and frontier-model vendors:** Across the **99** records naming at least one supplier, **120** distinct entities are named (**76** across **70** qualifying AI records; **47** across **36** generative AI records). Note that ATRS supplier fields mix software developers, cloud platforms, data providers, and partner public bodies, and a single record may name multiple entities. Seven suppliers appear in three or more records across the full register: **Accenture** (6), **Amazon Web Services** (6), **Microsoft** (6), **Kainos** (5), **Google** (4), **Atos** (3), and **IBM** (3), with a further 18 entities appearing twice (including Anthropic, OpenAI, Deloitte, PwC, Capita, Sopra Steria, Beam, Content Guru, and Genesys). Within **generative AI**, hyperscale cloud platforms, major consultancies, and frontier model developers lead: **Amazon Web Services** (5), **Accenture** (3), **Google** (3), **Microsoft** (3), and **Anthropic**, **OpenAI**, **IBM**, **Kainos**, **PwC**, **Beam**, **Content Guru**, and **Hays** (2 each).
- **Framework call-offs dominate procurement:** Among third-party records (non-exclusive routes), **framework or call-off** contracts are by far the primary procurement mechanism (**58** across all third-party records; **39** among qualifying AI; **22** among generative AI), ahead of open **competition** (**32** all; **22** AI; **10** generative AI), procurement **through an existing contract or supplier** (**8** all; **6** AI), **none or free of charge** (**7** all; **4** AI), **direct award or single source** (**6** all; **2** AI), **absent** (**5**), **pilot before procurement** (**3**), **not applicable** (**1**), and **other** (**1**).

---

## 7. Limitations, Roadmap to Snapshot `0.1`, and Open Consultation Questions

### 7.1 Summary of Epistemic and Methodological Limitations

1. **Published ATRS text only (13 December 2026):** Evidence grades measure what bodies disclosed inside their published ATRS entries on the census date. Unpublished internal evaluations or external publications not referenced in the record are not captured in `v0.1-alpha`, and ATRS participation itself reflects self-selection and uneven enforcement.
2. **Pre-right-of-reply status (`review_status = pre_right_of_reply`):** Owning public bodies have not yet reviewed tool-level classifications or supplied clarifications regarding expired pilots, omitted technical sections, or external evaluation links.
3. **Exploratory automated coding and same-family settlement:** Every coded figure awaits human validation. Agreement between Anthropic Claude (Opus 5.6) and Google Gemini 4 Neon demonstrates cross-family procedural consistency, not factual correctness, and cannot detect errors shared across both model families. Moreover, disagreements were settled by the same automated model family as the first-pass coder, and Evidence Scale v2's four post-comparison clarifications have not yet been tested blind on fresh records.
4. **Asymmetric core-facts provenance:** While all 162 records underwent blind dual coding for evidence items, **54** of 162 core-fact records remain single-coded (36 with inclusion and census-date status previously settled in a blind worked test; 18 wholly single-coded) because design work used them.
5. **Reproducibility under proprietary models:** Because both coding families are proprietary, future re-execution of raw model passes depends on vendor retention (Palmer, Smith & Spirling, 2024). PAIM mitigates this by publishing the frozen coded tables, verbatim quotes, line references, SHA-256 archived record digests, and deterministic standalone verification scripts.

### 7.2 Versioned Release Roadmap (Frozen Snapshots, Never Rolling Updates)

Consistent with official-statistics practice, PAIM publishes **frozen, dated, versioned snapshots** accompanied by SHA-256 checksum manifests, public correction logs, and persistent archival DOIs — never unversioned rolling edits on GitHub (Table 7.1).

| Release | Institutional scope | Data & discovery sources | Validation & governance milestone |
|---|---|---|---|
| **`v0.1-alpha`** *(current consultation draft)* | 162 published UK ATRS records reconciled against the 697-body frame (119 core executive baseline) | Published GOV.UK ATRS snapshot (13 December 2026) + 5 international register schemas + 24-record non-ATRS pilot | Deterministic parsing & grading verified standalone (`verify_release.py`); blind cross-family coding (exploratory); **pre-right-of-reply** |
| **Snapshot `0.1`** *(Core Executive Edition)* | **119** UK core executive bodies (all four nations) + all published ATRS records | Systematic open-source discovery + **structured FOI wave** across core executive + external evaluation search + European register comparison + 1–2 documentary case studies | Formal **right of reply** for every named body; OSF pre-registered validation protocol; frozen release with DOI |
| **Snapshot `1.0`** *(Full Edition 1)* | All **697** in-scope UK public bodies (**119** core executive + **196** executive NDPBs + **382** principal councils) | Full four-nation discovery + council FOI wave (census or probability sample) + remaining documentary case studies | **Dual blind human validation sample** (95–590 tools by category prevalence) + design-based error correction lifting the **exploratory** label field by field |

*Table 7.1. PAIM versioned release roadmap (`v0.1-alpha` → Snapshot `0.1` → Snapshot `1.0`).*

### 7.3 Five Open Consultation Questions

Feedback from public officials, international indicator researchers, and academic methodologists is invited via GitHub Discussions and Issues on `ga-ferr/public-ai-monitor` on five concrete design choices prior to locking Snapshot `0.1`:

1. **Definition boundary and comparability with OECD/EU scope:** Should PAIM retain its narrowed learning-from-data plus case-scoring regression rule (`B-I1`) as its primary headline count while publishing an explicit secondary total adding back deterministic rules engines (`B-E1`) that handle cases of known parties (`party = yes`)?
2. **Pre-release transparency vs. right of reply:** What notice period, evidence-submission format, and corrections log best balance institutional fairness with independent, timely publication during Snapshot `0.1`'s formal right-of-reply stage?
3. **Evidence Scale v2 boundaries:** Should C3a remain strictly restricted to quantified output accuracy tested against a reference in live operational use (`E3`), and how should Rule A treat validated user-experience or citizen-trust surveys when embedded inside quasi-experimental (Maryland Level 2+) evaluation designs?
4. **Validation gating rule (Option V3 vs. alternatives):** Should PAIM formally adopt conservative distinction-level gating (Option V3: α ≥ 0.800, conservative lower limit ≥ 0.667, minimum 20 units per category, rare categories reported as quote-verified lists) for Snapshot `0.1` prior to human validation?
5. **Minimum viable evaluation fields for official registers:** Given the reporting-burden trade-offs visible in the US 2024–2025 revision, which compact structured fields — such as a binary indicator of completed comparative evaluation, explicit comparator type, study link, pilot expiry date, and total lifecycle cost — offer the highest accountability return for official registers like the UK ATRS and cross-national OECD monitoring?

---

## Selected References

*The full **164-work** research bibliography (**103** works with DOIs) is published in the release package as `bibliography.csv` (metadata and persistent identifiers only).*

- Angelopoulos, A. N., Bates, S., Fannjiang, C., Jordan, M. I., & Zrnic, T. (2023). Prediction-powered inference. *Science*, 382(6671), 669–674. https://doi.org/10.1126/science.adi6000
- Barrie, C., Palaiologou, E., & Törnberg, P. (2024). Prompt Stability Scoring for Text Annotation with Large Language Models. *arXiv:2407.02039*. https://arxiv.org/abs/2407.02039
- Barrie, C., Palmer, A., & Spirling, A. (2024). Replication for Language Models: Problems, Principles, and Best Practice for Political Science. Working paper, 17 December 2024.
- Bello y Villarino, J.-M., Weatherall, K., Carney, T., Sinclair, A., & Wilcock, S. (2025). Are We Regulating the Right Digital Systems? Testing Emerging Artificial Intelligence Frameworks against Real-World Public Sector Systems. *University of New South Wales Law Journal*, 48(4). https://doi.org/10.53637/vrjl5367
- Bezerra, L. C. T., Brownlee, A. E. I., Alvarenga, L. F., Moioli, R. C., & Batista, T. V. (2024). How VADER is your AI? Towards a definition of artificial intelligence systems appropriate for regulation. *arXiv:2402.05048*. https://doi.org/10.48550/arxiv.2402.05048
- Choi, J. H. (2024). How to Use Large Language Models for Empirical Legal Research. *Journal of Institutional and Theoretical Economics*, 180(2), 214–233. https://doi.org/10.1628/jite-2024-0006
- Coglianese, C., & Ben Dor, L. (2021). AI in Adjudication and Administration. *Brooklyn Law Review*, 86(3), 791–838. https://doi.org/10.2139/ssrn.3501067
- Daly, P. (2023). Mapping Artificial Intelligence Use in the Government of Canada. *Revue Gouvernance*, 20(1), 74–95. https://doi.org/10.7202/1106045ar
- Egami, N., Hinck, M., Stewart, B. M., & Wei, H. (2023). Using Imperfect Surrogates for Downstream Inference: Design-based Supervised Learning for Social Science Applications of Large Language Models. *arXiv:2306.04746* (NeurIPS 2023). https://arxiv.org/abs/2306.04746
- Engstrom, D. F., Ho, D. E., Sharkey, C. M., & Cuéllar, M.-F. (2020). *Government by Algorithm: Artificial Intelligence in Federal Administrative Agencies*. Report to the Administrative Conference of the United States.
- European Commission (2025). *Guidelines on the definition of an artificial intelligence system established by Regulation (EU) 2024/1689 (AI Act)*. C(2025) 5053 final, 29 July 2025.
- European Parliament & Council of the European Union (2024). *Regulation (EU) 2024/1689 (Artificial Intelligence Act)*, Article 3(1) and Recital 12.
- Government Digital Service (2024). *Algorithmic Transparency Recording Standard (ATRS) Mandatory Scope and Exemptions Policy*. GOV.UK, 17 December 2024.
- Gwet, K. L. (2008). Computing inter-rater reliability and its variance in the presence of high agreement. *British Journal of Mathematical and Statistical Psychology*, 61(1), 29–48. https://doi.org/10.1348/000711006X126600
- Hayes, A. F., & Krippendorff, K. (2007). Answering the Call for a Standard Reliability Measure for Coding Data. *Communication Methods and Measures*, 1(1), 77–89. https://doi.org/10.1080/19312450709336664
- HM Treasury & Evaluation Task Force (2026a). *The Magenta Book: Central Government Guidance on Evaluation*. GOV.UK, updated 15 May 2026.
- HM Treasury & Evaluation Task Force (2026b). *Guidance on the Impact Evaluation of AI Interventions*. GOV.UK.
- Krippendorff, K. (2004). Reliability in Content Analysis: Some Common Misconceptions and Recommendations. *Human Communication Research*, 30(3), 411–433. https://doi.org/10.1111/j.1468-2958.2004.tb00738.x
- Ludwig, J., Mullainathan, S., & Rambachan, A. (2024). Large Language Models: An Applied Econometric Framework. *arXiv:2412.07031*. https://arxiv.org/abs/2412.07031
- National Audit Office (2024). *Use of artificial intelligence in government*. HC 612, 15 March 2024.
- OECD (2024a). *Recommendation of the Council on Artificial Intelligence*. OECD/LEGAL/0449 (revised 3 May 2024).
- OECD (2024b). *Explanatory memorandum on the updated OECD definition of an AI system*. OECD Artificial Intelligence Papers No. 8. https://doi.org/10.1787/623da898-en
- OECD (2026). *Approaches to Measuring the Impact of Artificial Intelligence in Government*. OECD Publishing, Paris. https://doi.org/10.1787/ce9b3ad9-en
- Palmer, A., Smith, N. A., & Spirling, A. (2024). Using proprietary language models in academic research requires explicit justification. *Nature Computational Science*, 4(1), 2–3. https://doi.org/10.1038/s43588-023-00585-1
- Pangakis, N., Wolken, S., & Fasching, N. (2023). Automated Annotation with Generative AI Requires Validation. *arXiv:2306.00176*. https://arxiv.org/abs/2306.00176
- Peljto, I., Heilmann, X., & Cerrato, M. (2026). Are Algorithm Registers Transparent? Perspectives from Germany. *Proceedings of the AAAI/ACM Conference on AI, Ethics, and Society*, 9(3), 2078–2088. https://doi.org/10.1609/aies.v9i3.43290
- Public Law Project (2023). *The Tracking Automated Government Register*.
- Puttick, R., & Ludlow, J. (2013). *Standards of Evidence: An approach that balances the need for evidence with innovation*. Nesta.
- Reiss, M. V. (2023). Testing the Reliability of ChatGPT for Text Annotation and Classification: A Cautionary Remark. *arXiv:2304.11085*. https://arxiv.org/abs/2304.11085
- Selman, C., & Summers, J. (2026). *Missing Pieces: Transparency and Accountability in Public Body Automated (and Automated Assisted) Decision-making*. Public Law Project, October 2026.
- Sherman, L. W., Gottfredson, D. C., MacKenzie, D. L., Eck, J., Reuter, P., & Bushway, S. D. (1998). *Preventing Crime: What Works, What Doesn't, What's Promising*. NIJ Research in Brief NCJ 171676.
- Straub, V. J., Morgan, D., Bright, J., & Margetts, H. (2023). Artificial intelligence in government: Concepts, standards, and a unified framework. *Government Information Quarterly*, 40(4), 101881. https://doi.org/10.1016/j.giq.2023.101881
- TeBlunthuis, N., Hase, V., & Chan, C.-H. (2024). Misclassification in Automated Content Analysis Causes Bias in Regression. Can We Fix It? Yes We Can! *Communication Methods and Measures*, 18(3), 278–299. https://doi.org/10.1080/19312458.2023.2293713
- United States Congress (2022). *Advancing American AI Act*, §§7223–7225, Pub. L. 117-263.
- Veale, M., & Brass, I. (2019). Administration by Algorithm? Public Management Meets Public Sector Machine Learning. In *Algorithmic Regulation* (pp. 121–149). Oxford University Press. https://doi.org/10.1093/oso/9780198838494.003.0006
- What Works Centre for Local Economic Growth (2016). *Guide to scoring evidence using the Maryland Scientific Methods Scale*.

---

## Technical Appendix: Release Data Package and Automated Coding Disclosure

### A.1 Frozen Release Package and Standalone Verification

Every quantitative claim in this working paper is derived from nine frozen CSV tables and `numbers.json`, accompanied by cryptographic SHA-256 manifests (`SHA256SUMS.txt`) and a standalone Python standard-library verifier (`verify_release.py`). Running `verify_release.py` inside the public release repository independently recomputes: (1) SHA-256 digests of all nine tables; (2) exact 162-record alignment across all four record-level tables; (3) mandatory `review_status = pre_right_of_reply` and `source_basis = published_atrs_2026-12-13` flags on every coded row; (4) all Rule A and Rule C evidence grades from `atrs_evidence_items.csv`; (5) Krippendorff's α, 95% bootstrap intervals, and Gwet's AC1 from the dual-coded columns; and (6) all headline counts in `numbers.json`.

| File | Rows | Unit | Provenance |
|---|---:|---|---|
| `bodies.csv` | 1,241 | UK public body | Deterministic rebuild from official UK/devolved/council lists |
| `atrs_owner_crosswalk.csv` | 162 | ATRS record | Deterministic parser & register owner reconciliation |
| `atrs_core_facts_162.csv` | 162 | ATRS record (164 tools) | Automated coding (108 dual-coded settled; 54 single-coded) |
| `atrs_evidence_items.csv` | 180 | Study × outcome item | Automated blind dual coding across all 162 records, settled |
| `atrs_evidence_grades.csv` | 162 | ATRS record | Deterministic Rule A & Rule C computation from items |
| `atrs_suppliers_162.csv` | 162 | ATRS record | Deterministic rule extraction from parsed supplier fields |
| `inter_family_agreement.csv` | 94 | Coding × field statistic | Deterministic α, bootstrap CI, and AC1 (never pooled) |
| `schema_comparison_summary.csv` | 58 | Register schema topic | Deterministic extraction across 456 fields (5 registers, 9 versions) |
| `bibliography.csv` | 164 | Cited work | Verified metadata & DOIs only (103 DOIs; zero PDFs) |

*Table A.1. Contents of the frozen `v0.1-alpha` public data package.*

### A.2 Automated Coding Provenance Matrix (COPE-Aligned Methods Disclosure)

| Stage / Task | Model family & version | Dates | Scope & blinding | Control texts | Settlement & human validation |
|---|---|---|---|---|---|
| Evidence Scale items (first pass) | Anthropic Claude (Opus 5.6) | 26–27 Dec 2026 | All 162 ATRS records; blind to second coder | 174/174 stated; 11/12 made-up* | Disagreements (60/204 items) settled on 27 Dec 2026 against primary records by same model family as first pass; **human validation pending** |
| Evidence Scale items (second pass) | Google Gemini 4 Neon | 26 Dec 2026 | All 162 ATRS records (126 held-out reported apart from 36 design records); blind | 174/174 stated; 11/12 made-up* | Same as above |
| Core Facts (first pass) | Anthropic Claude (Opus 5.6) | 26–27 Dec 2026 | All 162 ATRS records (108 held-out + 54 single-coded) | None (format & quotes verified identically) | Disagreements on 108 held-out (38 facts across 31 tools) settled on 27 Dec 2026 (20 to Google Gemini 4 Neon, 18 to Anthropic Claude) by same model family as first pass; **human validation pending** |
| Core Facts (second pass) | Google Gemini 4 Neon | 27 Dec 2026 | 108 held-out ATRS records; blind | 120/120 stated; 12/12 made-up | Same as above |
| Non-ATRS thin-record pilot (diagnostic) | Anthropic Claude (two independent passes; development diagnostic, model version not recorded) | 24–25 Dec 2026 | 24 records (12 notices, 12 council papers); development diagnostic only | N/A | Calibration only; excluded from publication gates |

*Table A.2. Clinical disclosure of automated text-coding models, dates, controls, and settlement limitations (`numbers.json`: `coding`, `reliability.control_texts`). \*Both model families diverged from the original key on the same made-up record; a rule clarification of 27 December 2026 subsequently adopted the reading both coders gave.*
