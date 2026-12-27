# Data dictionary: Public AI Monitor `v0.1-alpha`

This file describes the nine CSV tables in [`data/`](data/) and the summary file [`numbers.json`](numbers.json).

> **Status.** All coded values are **exploratory**: they come from automated coding, and human validation is pending. They rest only on the ATRS records published on GOV.UK on 13 December 2026 (`source_basis: published_atrs_2026-12-13`), before any right of reply (`review_status: pre_right_of_reply`).

## The tables at a glance

| Table | Rows | Columns | One row is | How the values were made |
|---|---:|---:|---|---|
| [`bodies.csv`](#bodiescsv) | 1,241 | 12 | a public body | By rule, from official lists |
| [`atrs_owner_crosswalk.csv`](#atrs_owner_crosswalkcsv) | 162 | 17 | an ATRS record | By rule, from parsed records |
| [`atrs_core_facts_162.csv`](#atrs_core_facts_162csv) | 162 | 42 | an ATRS record | Automated coding: 108 records dual-coded and settled, 54 single-coded |
| [`atrs_evidence_items.csv`](#atrs_evidence_itemscsv) | 180 | 26 | a study and outcome | Automated coding, blind and dual, then settled |
| [`atrs_evidence_grades.csv`](#atrs_evidence_gradescsv) | 162 | 16 | an ATRS record | By rule, from the evidence items |
| [`atrs_suppliers_162.csv`](#atrs_suppliers_162csv) | 162 | 23 | an ATRS record | By rule, from parsed records |
| [`inter_family_agreement.csv`](#inter_family_agreementcsv) | 94 | 11 | a field in a set of records | Calculated from the two blind codings |
| [`schema_comparison_summary.csv`](#schema_comparison_summarycsv) | 58 | 22 | a topic | Fields extracted by script, sorted into topics by one reader |
| [`bibliography.csv`](#bibliographycsv) | 164 | 14 | a cited work | Bibliographic records |

## Conventions

- **Format.** The files are UTF-8, comma-separated, with one header row. Quoted cells can contain line breaks, so read them with a CSV parser and not line by line.
- **Joining.** `record_id` joins the record-level tables, and `paim_id` (`owner_paim_id` in the supplier table) joins an owner to `bodies.csv`.
- **Empty cells.** An empty cell means that the column does not apply to the row, or that the source gives no value. The column's description says which. It is never a zero or a "no".
- **Line numbers.** `L0012` is line 12 of the parsed text of the archived record. That text is not in this repository, so the quote is the way to find a passage on GOV.UK.
- **Filled** is the number of rows with a value. **Values** lists every value with its number of rows, where the column has a short fixed list.
- **Model names in columns.** A column ending in `_google_gemini_4_neon` or `_anthropic_claude` holds the value from that blind coding, before settlement. The Anthropic Claude version was Opus 5.6.
- **Integrity.** `data/SHA256SUMS.txt` holds the SHA-256 digest of each table.

## `bodies.csv`

**UK public bodies audited for the sampling frame.** One row for each body, in scope or not. Built by rule from official central, devolved and council lists.

1,241 rows, 12 columns.

| # | Column | Type | Filled | Description | Values |
|---:|---|---|---:|---|---|
| 1 | `paim_id` | text | 1,241 | Permanent identifier of the body on the Monitor's register |  |
| 2 | `name` | text | 1,241 | Name of the body |  |
| 3 | `nation` | text | 1,241 | List the body comes from. `UK` means GOV.UK's list of organisations; councils in England are under `England` | `UK` (349); `England` (317); `Wales` (233); `Northern Ireland` (181); `Scotland` (161) |
| 4 | `tier` | text | 1,241 | Level of government | `devolved` (510); `local` (382); `central` (349) |
| 5 | `format` | text | 1,237 | Type of body, in the words of the source list. Empty where the source gives none |  |
| 6 | `in_scope` | yes/no | 1,241 | Whether the body is in the Monitor's scope | `yes` (697); `no` (544) |
| 7 | `stratum` | text | 697 | Sampling stratum. Empty for bodies out of scope | `principal_council` (382); `exec_ndpb_clean` (196); `core_executive` (119) |
| 8 | `snapshot_introduced` | decimal | 697 | First snapshot that covers the body. Empty for bodies out of scope | `1.0` (578); `0.1` (119) |
| 9 | `excluded_at` | text | 544 | Stage at which a body was left out. Empty for bodies in scope | `listing` (468); `functional filter` (76) |
| 10 | `exclusion_reason` | text | 544 | Reason for leaving the body out. Empty for bodies in scope |  |
| 11 | `atrs_mandate` | text | 1,241 | How the ATRS scope policy applies to the body | `not_assessed` (468); `recommended` (382); `not_covered_devolved` (189); `conditional` (159); `mandatory` (43) |
| 12 | `govuk_slug` | text | 763 | The body's identifier in GOV.UK addresses. Empty where it has no GOV.UK organisation page |  |

**Codes**

- `stratum`: `core_executive` (departments, executive agencies and devolved governments); `exec_ndpb_clean` (executive non-departmental public bodies and other arm's-length bodies that pass the functional filter); `principal_council` (principal councils).
- `excluded_at`: `listing` (the type of body is not one of those counted); `functional filter` (its function, such as health care or policing, is left out in all four nations).
- `atrs_mandate`: `mandatory` (a department, or an arm's-length body that the policy names as in scope); `conditional` (another central agency or public body, covered only if it delivers public or frontline services); `recommended` (a council, for which the standard is voluntary); `not_covered_devolved` (a devolved body, on which the policy is silent); `not_assessed` (left out at listing).

Columns on freedom of information law are omitted from this release, pending legal verification.

## `atrs_owner_crosswalk.csv`

**Who owns the tool in each record.** One row for each ATRS record. Compares the organisation in the GOV.UK metadata with the owner named in the record, and joins that owner to `bodies.csv`. Built by rule.

162 rows, 17 columns.

| # | Column | Type | Filled | Description | Values |
|---:|---|---|---:|---|---|
| 1 | `record_id` | text | 162 | Identifier of the ATRS record: the last part of its GOV.UK address. Joins all record-level tables |  |
| 2 | `title` | text | 162 | Title of the record on GOV.UK |  |
| 3 | `url` | URL | 162 | Address of the record on GOV.UK |  |
| 4 | `metadata_org` | text | 162 | Organisation in the GOV.UK metadata, as an identifier |  |
| 5 | `metadata_org_title` | text | 147 | Name of that organisation on GOV.UK. Empty where it is not on GOV.UK's list |  |
| 6 | `owner_in_record` | text | 162 | Owner as the record itself states it (field 1.1 in recent templates) |  |
| 7 | `owner_line` | text | 162 | Line or lines of the parsed record naming the owner |  |
| 8 | `owner_check` | text | 162 | Result of comparing the two | `match` (72); `related_org` (51); `outside_govuk_match` (13); `related_via_successor` (13); `differs` (8); `near_match` (3); `outside_govuk_unverified` (2) |
| 9 | `match_method` | text | 159 | Rule that identified the owner. Empty where none applied | `metadata_org_named` (64); `single_named_org` (55); `metadata_org_listed` (13); `single_named_org+unit_parent` (7); `metadata_org_named+successor` (6); `name_on_a_list` (5); `unit_named_in_record+unit_parent` (5); `single_named_org+successor` (4) |
| 10 | `outcome` | text | 162 | Whether the owner was joined to the Monitor's register | `listed` (152); `unresolved` (7); `not_in_lists` (3) |
| 11 | `paim_id` | text | 152 | Identifier of the owner in `bodies.csv`. Empty where not joined |  |
| 12 | `body_name` | text | 155 | Name of the owner once identified |  |
| 13 | `body_nation` | text | 152 | Nation of the owner, as in `bodies.csv` | `UK` (137); `England` (12); `Wales` (3) |
| 14 | `body_stratum` | text | 162 | Stratum of the owner | `core_executive` (101); `exec_ndpb_clean` (23); `out_of_scope` (16); `principal_council` (12); `not_on_register` (10) |
| 15 | `template_version` | decimal | 162 | Version of the ATRS template that the record follows | `3.0` (89); `4.0` (62); `1.1` (7); `2.1` (4) |
| 16 | `version_label` | text | 162 | Version as the record labels it | `v3.0` (66); `v4.0` (59); `3.0` (14); `v3` (8); `v1.1` (7); `v2.1` (4); `4` (2); `4.0` (2) |
| 17 | `note` | text | 38 | Explanation of the match, where one is needed |  |

**Codes**

- `owner_check`: `match` (the record names the metadata organisation); `near_match` (the same, spelt differently); `related_org` (its parent or child on GOV.UK); `related_via_successor` (related through an organisation that replaced another); `outside_govuk_match` (the same, for an organisation outside GOV.UK's list); `outside_govuk_unverified` (outside that list, and not confirmed by the wording); `differs` (another organisation). `differs` reports a difference and does not say which source is right.
- `match_method`: `metadata_org_named` (the record names the metadata organisation); `single_named_org` (the record names exactly one GOV.UK organisation); `metadata_org_listed` (the metadata organisation is outside GOV.UK's list and the record names it, so it was looked up among the listed bodies; four of the 13 were not found); `name_on_a_list` (the name is that of exactly one listed council or devolved body); `unit_named_in_record` (the record names the unit that has the tool). `+successor` means that a closed organisation was joined to the one that replaced it, and `+unit_parent` that a unit was joined to its parent department.
- `outcome`: `listed` (joined to a body in `bodies.csv`); `not_in_lists` (identified, and of a type outside the lists); `unresolved` (no single body could be identified).
- `body_stratum`: as in `bodies.csv`, with `out_of_scope` (on the register and out of scope) and `not_on_register` (not joined).

## `atrs_core_facts_162.csv`

**Whether each tool counts as AI, and how it is used.** One row for each ATRS record. **Exploratory:** the values come from automated coding, settled where two blind codings differed. Two records describe two tools each, with the same values for both, so the 162 rows stand for 164 tools.

162 rows, 42 columns.

| # | Column | Type | Filled | Description | Values |
|---:|---|---|---:|---|---|
| 1 | `record_id` | text | 162 | Identifier of the ATRS record: the last part of its GOV.UK address. Joins all record-level tables |  |
| 2 | `title` | text | 162 | Title of the record on GOV.UK |  |
| 3 | `tools` | integer | 162 | Number of tools the record describes | `1` (160); `2` (2) |
| 4 | `coding` | text | 162 | How far the core facts were checked. Report figures for the two groups separately, or state the split | `dual_coded_settled` (108); `single_coded` (54) |
| 5 | `worked_test` | yes/no | 162 | Whether inclusion and census-date status had been settled earlier, in a separate blind double coding | `no` (126); `yes` (36) |
| 6 | `result` | text | 162 | Whether the tool is AI under the Monitor's definition | `in` (111); `out` (47); `thin` (4) |
| 7 | `clause` | text | 162 | Clause of the definition that decided the result | `B-I1` (111); `B-E1` (32); `B-E3` (12); `B-E0` (4); `supplied` (3) |
| 8 | `thin_kind` | text | 4 | Kind of thin record. Empty for all others | `AI-claimed thin record` (2); `unclaimed lead` (2) |
| 9 | `counted_t1` | yes/no | 162 | Whether the tool counts on the census date, 13 December 2026: it is in, and in pilot, beta or production, with its stage verified | `yes` (86); `no` (76) |
| 10 | `upper_t1` | yes/no | 162 | Whether the tool is added at the upper end of the census-date range: a thin record that claims AI and is in use | `no` (161); `yes` (1) |
| 11 | `technique_family` | text | 162 | Family of technique, given for all records, including those that are out | `generative_ai` (56); `other_ml` (51); `rules_or_other` (43); `predictive_statistics` (8); `not_stated` (4) |
| 12 | `body_ai_claim` | yes/no | 162 | Whether the record itself says that the tool uses AI, machine learning or generative AI | `yes` (95); `no` (67) |
| 13 | `party` | yes/no | 162 | Whether a public body uses the output in handling the case of an identified party: an individual, household, organisation, premises or place | `yes` (87); `no` (75) |
| 14 | `public` | yes/no | 162 | Whether people or organisations outside public bodies use the tool, or receive its output | `no` (92); `yes` (70) |
| 15 | `internal` | yes/no | 162 | Whether staff of a public body use the output in their work | `yes` (133); `no` (29) |
| 16 | `aggregate` | yes/no | 162 | Whether the output is used only as totals or general conditions, never for a single case | `no` (151); `yes` (11) |
| 17 | `stage` | text | 162 | Stage given by the register | `production` (97); `beta-pilot` (22); `private-beta` (14); `public-beta` (12); `pre-deployment` (10); `retired` (7) |
| 18 | `stage_updated` | date | 162 | Date of the record's last public update |  |
| 19 | `stage_in_text` | text | 162 | What the record's own text says about the stage | `agrees` (129); `differs` (17); `silent` (13); `alpha` (3) |
| 20 | `term_end` | text | 162 | End of any period to which the record limits the present stage: a date, `undated` or `none` | `none` (147); `undated` (10); `2025-03-31` (1); `2025-11-30` (1); `2026-03-31` (1); `2026-04-30` (1); `2027-04-30` (1) |
| 21 | `stage_mark` | text | 14 | Caution on the stage. Empty where there is none | `stage_unverified` (13); `uncertain` (1) |
| 22 | `general_assistant` | yes/no | 162 | Whether the product is a general-purpose assistant | `no` (161); `yes` (1) |
| 23 | `embedded` | yes/no | 121 | Whether the AI is an extra inside a product sold for another purpose. Empty where the question does not arise | `no` (114); `yes` (7) |
| 24 | `own_setup` | text | 162 | Whether the body gave a bought product its own instructions, sources or training data | `not_applicable` (123); `yes` (27); `no` (6); `not_stated` (6) |
| 25 | `product` | text | 162 | Whether the tool stands alone or is a feature of a product used as supplied | `tool in its own right` (159); `used as supplied` (3) |
| 26 | `decided` | text | 42 | Names of the facts decided individually at settlement, separated by semicolons. Empty where there are none |  |
| 27 | `result_google_gemini_4_neon` | text | 108 | `result` in the blind coding by Google Gemini 4 Neon, before settlement. Empty for single-coded records | `in` (78); `out` (27); `thin` (3) |
| 28 | `result_anthropic_claude` | text | 108 | `result` in the blind coding by Anthropic Claude, before settlement. Empty for single-coded records | `in` (78); `out` (26); `thin` (4) |
| 29 | `counted_t1_google_gemini_4_neon` | yes/no | 108 | `counted_t1` in the blind coding by Google Gemini 4 Neon, before settlement. Empty for single-coded records | `yes` (67); `no` (41) |
| 30 | `counted_t1_anthropic_claude` | yes/no | 108 | `counted_t1` in the blind coding by Anthropic Claude, before settlement. Empty for single-coded records | `yes` (66); `no` (42) |
| 31 | `technique_family_google_gemini_4_neon` | text | 108 | `technique_family` in the blind coding by Google Gemini 4 Neon, before settlement. Empty for single-coded records | `generative_ai` (39); `other_ml` (36); `rules_or_other` (25); `predictive_statistics` (5); `not_stated` (3) |
| 32 | `technique_family_anthropic_claude` | text | 108 | `technique_family` in the blind coding by Anthropic Claude, before settlement. Empty for single-coded records | `generative_ai` (39); `other_ml` (37); `rules_or_other` (25); `predictive_statistics` (4); `not_stated` (3) |
| 33 | `party_google_gemini_4_neon` | yes/no | 108 | `party` in the blind coding by Google Gemini 4 Neon, before settlement. Empty for single-coded records | `yes` (56); `no` (52) |
| 34 | `party_anthropic_claude` | yes/no | 108 | `party` in the blind coding by Anthropic Claude, before settlement. Empty for single-coded records | `yes` (62); `no` (46) |
| 35 | `public_google_gemini_4_neon` | yes/no | 108 | `public` in the blind coding by Google Gemini 4 Neon, before settlement. Empty for single-coded records | `no` (68); `yes` (40) |
| 36 | `public_anthropic_claude` | yes/no | 108 | `public` in the blind coding by Anthropic Claude, before settlement. Empty for single-coded records | `no` (63); `yes` (45) |
| 37 | `internal_google_gemini_4_neon` | yes/no | 108 | `internal` in the blind coding by Google Gemini 4 Neon, before settlement. Empty for single-coded records | `yes` (86); `no` (22) |
| 38 | `internal_anthropic_claude` | yes/no | 108 | `internal` in the blind coding by Anthropic Claude, before settlement. Empty for single-coded records | `yes` (87); `no` (21) |
| 39 | `aggregate_google_gemini_4_neon` | yes/no | 108 | `aggregate` in the blind coding by Google Gemini 4 Neon, before settlement. Empty for single-coded records | `no` (102); `yes` (6) |
| 40 | `aggregate_anthropic_claude` | yes/no | 108 | `aggregate` in the blind coding by Anthropic Claude, before settlement. Empty for single-coded records | `no` (102); `yes` (6) |
| 41 | `review_status` | text | 162 | Status flag. No public body has yet reviewed the coded values in this row | `pre_right_of_reply` (162) |
| 42 | `source_basis` | text | 162 | Source flag. The coded values rest on the ATRS text published on GOV.UK as archived on 13 December 2026 | `published_atrs_2026-12-13` (162) |

**Codes**

- `coding`: `dual_coded_settled` (coded blind by two model families, with differences settled); `single_coded` (coded by one family, because the record had been used in designing the method).
- `result`: `in`; `out`; `thin` (the record does not establish whether the tool learns from data).
- `clause`: `B-I1` (in: machine learning, or a predictive statistical model that scores single cases); `B-E0` (thin record); `B-E1` (out: rules or formulas written by people); `B-E3` (out: an established statistical or optimisation method); `supplied` (out: AI inside an ordinary commercial product, used as supplied). Clause `B-E2`, for basic data processing, applies to no record.
- `thin_kind`: `AI-claimed thin record` (the record says that the tool uses AI); `unclaimed lead` (it does not).
- `technique_family`: `generative_ai`; `other_ml` (other machine learning); `predictive_statistics` (a statistical model that scores single cases); `rules_or_other`; `not_stated`.
- `stage`: the register's own labels. `beta-pilot` is a label that does not tell a pilot from a beta.
- `stage_in_text`: `agrees` (with the label); `differs`; `silent`; `alpha` (the text describes an alpha).
- `stage_mark`: `stage_unverified` (a pilot or beta whose stated term has, or may have, ended; not counted on the census date); `uncertain` (the text describes an alpha).
- `own_setup`: `yes`; `no`; `not_stated`; `not_applicable` (the tool was built for the body).

`party`, `public` and `internal` can all be `yes` for one tool. `aggregate` and `party` cannot both be. `embedded`, `own_setup` and `stage_in_text` were coded less reliably than the other facts (α between 0.76 and 0.79).

## `atrs_evidence_items.csv`

**Each piece of evidence reported.** One row for each study and measured outcome; all technical tests by one kind of tester share a row. **Exploratory:** coded blind by two model families on all 162 records, then settled. The 26 records with no completed test have no row.

180 rows, 26 columns.

| # | Column | Type | Filled | Description | Values |
|---:|---|---|---:|---|---|
| 1 | `item_id` | text | 180 | Identifier of the item: the record's sample number, then the item's number |  |
| 2 | `record_id` | text | 180 | Identifier of the ATRS record: the last part of its GOV.UK address. Joins all record-level tables |  |
| 3 | `sample_no` | integer | 180 | Number of the record in the evidence coding, from 1 to 162 |  |
| 4 | `study` | integer | 180 | Number of the study within the record | `1` (140); `2` (34); `3` (6) |
| 5 | `kind` | text | 180 | Kind of evidence | `technical_test` (151); `user_feedback` (15); `evaluation` (14) |
| 6 | `design` | text | 180 | Design of the study | `technical_test` (151); `user_feedback` (16); `before_after` (7); `comparison_only` (6) |
| 7 | `outcome` | text | 180 | What was measured | `technical` (151); `user_experience` (18); `efficiency` (8); `service` (3) |
| 8 | `effect` | text | 180 | Whether the record reports a result for this outcome | `none` (153); `size` (18); `direction` (9) |
| 9 | `direction_of_effect` | text | 180 | What was found | `not_reported` (153); `favourable` (22); `mixed` (3); `unfavourable` (2) |
| 10 | `measurement` | text | 180 | How the result was obtained. `na` where no result is reported | `na` (110); `measured` (49); `not_stated` (15); `self_reported` (6) |
| 11 | `control_variables` | yes/no | 180 | Whether the analysis allowed for other causes | `no` (180) |
| 12 | `replication` | yes/no | 180 | Whether the result was found again in a second study or place | `no` (179); `yes` (1) |
| 13 | `cost_reported` | yes/no | 180 | Whether the cost of the tool is given beside the result | `no` (180) |
| 14 | `setting` | text | 180 | For a technical test, which cases it used. Otherwise `na` | `test_cases` (95); `na` (29); `not_stated` (22); `in_use` (18); `both` (16) |
| 15 | `figure` | text | 180 | For a technical test, whether it reports a figure for how often or how closely outputs are right. Otherwise `na` | `no` (101); `yes` (50); `na` (29) |
| 16 | `tester` | text | 180 | Who ran the study or test | `not_stated` (80); `internal` (79); `vendor` (17); `independent` (4) |
| 17 | `publication` | text | 180 | Whether a report is named or linked | `none` (168); `linked` (11); `named` (1) |
| 18 | `study_named` | text | 180 | For an evaluation, whether the record says which study or activity gave the result. Otherwise `na` | `na` (166); `no` (7); `yes` (7) |
| 19 | `evidence_date` | text | 180 | Date of the study or its report: a year, or a year and month | `not_stated` (165); `2024` (3); `2026` (3); `2024-11` (2); `2020-01` (1); `2024-03` (1); `2025` (1); `2025-03` (1); `2025-05` (1); `2026-04` (1); `2026-10` (1) |
| 20 | `sms` | integer | 11 | Level on the Maryland Scientific Methods Scale (rule A). Empty where the item cannot be scored | `1` (11) |
| 21 | `line` | text | 180 | Line or lines of the parsed record holding the quote |  |
| 22 | `quote` | text | 180 | Passage of the record on which the item rests, word for word |  |
| 23 | `coding` | text | 180 | Whether both blind codings gave the item or it was settled afterwards | `both blind coders` (135); `settled after the blind double coding` (45) |
| 24 | `note` | text | 58 | Remark on how the item was read |  |
| 25 | `review_status` | text | 180 | Status flag. No public body has yet reviewed the coded values in this row | `pre_right_of_reply` (180) |
| 26 | `source_basis` | text | 180 | Source flag. The coded values rest on the ATRS text published on GOV.UK as archived on 13 December 2026 | `published_atrs_2026-12-13` (180) |

**Codes**

- `kind`: `evaluation` (a result already obtained on something beyond the quality of the output, set against a stated comparison or gathered from users); `user_feedback` (users' views, with no such result); `technical_test` (a completed test of whether outputs are right).
- `design`: `before_after` (before and after, with no comparison group); `comparison_only` (an unmatched comparison); `user_feedback`; `technical_test`. The scale also provides for stronger designs, which no record reports.
- `outcome`: `service` (an outcome for the people served); `user_experience`; `efficiency` (time, cost or throughput); `technical` (whether outputs are right).
- `effect`: `none` (no result reported); `direction` (better, worse or the same, with no number); `size` (a number).
- `direction_of_effect`: `favourable`; `mixed`; `unfavourable`; `not_reported`. The scale also has `null` (no change), which no item takes.
- `measurement`: `measured` (the record says how); `self_reported` (it rests on what users or staff say); `not_stated`.
- `setting`: `test_cases` (prepared, past or simulated cases); `in_use` (outputs given in real service); `both`; `not_stated`.
- `tester`: `independent` (a third party with no stake); `internal` (the body itself); `vendor` (the supplier); `not_stated`.

`cost_reported` and `control_variables` are `no` in every row.

## `atrs_evidence_grades.csv`

**The evidence class of each record.** One row for each ATRS record, worked out by rule from `atrs_evidence_items.csv`. **Exploratory**, because the items are. A grade describes the published evidence for a tool, not the body that published it.

162 rows, 16 columns.

| # | Column | Type | Filled | Description | Values |
|---:|---|---|---:|---|---|
| 1 | `record_id` | text | 162 | Identifier of the ATRS record: the last part of its GOV.UK address. Joins all record-level tables |  |
| 2 | `sample_no` | integer | 162 | Number of the record in the evidence coding, from 1 to 162 |  |
| 3 | `class` | text | 162 | Evidence class (rule C) | `C3b` (118); `C4` (26); `C2a` (9); `C3a` (7); `C1` (1); `C2b` (1) |
| 4 | `class_label` | text | 162 | The class in words | `Test on prepared cases, or described test` (118); `No completed test of the tool reported` (26); `Comparative evaluation, no report named` (9); `Quantified technical performance in live use` (7); `Comparative evaluation with a report named or linked` (1); `Evaluation from user feedback alone` (1) |
| 5 | `level` | integer | 10 | Highest level on the Maryland Scientific Methods Scale among the record's evaluations (rule A). Empty where there is none to score | `1` (10) |
| 6 | `evaluations` | integer | 162 | Number of evaluation studies reported | `0` (151); `1` (9); `2` (2) |
| 7 | `study_named` | yes/no | 11 | Whether the record names the study or activity behind an evaluation. Empty where it reports none | `no` (6); `yes` (5) |
| 8 | `direction_of_effect` | text | 11 | What each evaluation found, as `outcome: direction`, separated by semicolons | `efficiency: favourable` (5); `service: favourable` (2); `efficiency: favourable; user_experience: favourable` (1); `efficiency: favourable; user_experience: not_reported` (1); `efficiency: mixed; user_experience: mixed` (1); `service: unfavourable` (1) |
| 9 | `items` | integer | 162 | Number of evidence items | `1` (100); `2` (28); `0` (26); `3` (8) |
| 10 | `highest_independence` | text | 136 | Most independent tester among the items. Empty where there is no item | `internal` (66); `not_stated` (54); `vendor` (12); `independent` (4) |
| 11 | `testers` | text | 136 | All kinds of tester among the items | `not_stated` (54); `internal` (49); `internal; not_stated` (13); `vendor` (10); `internal; vendor` (4); `independent; internal` (2); `vendor; not_stated` (2); `independent; internal; not_stated` (1); `independent; not_stated` (1) |
| 12 | `agreement_set` | text | 162 | Set to which the record belongs when agreement is measured | `held_out_126` (126); `apart_36` (36) |
| 13 | `class_google_gemini_4_neon` | text | 162 | Class from the blind coding by Google Gemini 4 Neon, before settlement | `C3b` (111); `C4` (26); `C2a` (14); `C3a` (8); `C2b` (2); `C1` (1) |
| 14 | `class_anthropic_claude` | text | 162 | Class from the blind coding by Anthropic Claude, before settlement | `C3b` (110); `C2a` (21); `C4` (20); `C3a` (8); `C2b` (2); `C1` (1) |
| 15 | `review_status` | text | 162 | Status flag. No public body has yet reviewed the coded values in this row | `pre_right_of_reply` (162) |
| 16 | `source_basis` | text | 162 | Source flag. The coded values rest on the ATRS text published on GOV.UK as archived on 13 December 2026 | `published_atrs_2026-12-13` (162) |

**Codes**

- `class`: `C1` (comparative evaluation with a report named or linked); `C2a` (comparative evaluation, no report named); `C2b` (evaluation from user feedback alone); `C3a` (quantified technical performance in live use); `C3b` (test on prepared cases, or described test); `C4` (no completed test of the tool reported).
- `level`: from 1 to 5. Level 3 is the minimum that supports a causal conclusion. All ten levels here are 1.
- `agreement_set`: `held_out_126` (records that played no part in writing the evidence rules); `apart_36` (records that did). The two sets are never pooled.

**How to report the evaluations.** Give the number of records with an evaluation (11) together with the number that name the study or activity behind it (5) and the direction of effect.

## `atrs_suppliers_162.csv`

**Who made or supplied each tool.** One row for each ATRS record. Read by rule from the record's own fields on third-party involvement, suppliers and procurement; no value was coded by a model or a person.

162 rows, 23 columns.

| # | Column | Type | Filled | Description | Values |
|---:|---|---|---:|---|---|
| 1 | `record_id` | text | 162 | Identifier of the ATRS record: the last part of its GOV.UK address. Joins all record-level tables |  |
| 2 | `owner_paim_id` | text | 152 | Identifier of the owner in `bodies.csv`. Empty where not joined |  |
| 3 | `owner_name` | text | 162 | Name of the owner; where it is not on the register, as the record gives it |  |
| 4 | `owner_on_register` | yes/no | 162 | Whether the owner is on the Monitor's register | `yes` (152); `no` (10) |
| 5 | `owner_stratum` | text | 152 | Stratum of the owner. Empty where not on the register | `core_executive` (101); `exec_ndpb_clean` (23); `out_of_scope` (16); `principal_council` (12) |
| 6 | `edition_introduced` | decimal | 162 | First snapshot that covers the record | `0.1` (162) |
| 7 | `owner_edition` | decimal | 136 | First snapshot that covers the owner. Empty where the owner is out of scope or not on the register | `0.1` (101); `1.0` (35) |
| 8 | `template_version` | decimal | 162 | Version of the ATRS template that the record follows | `3.0` (89); `4.0` (62); `1.1` (7); `2.1` (4) |
| 9 | `involvement` | text | 162 | Answer to the template's question on third-party involvement | `yes` (93); `no` (62); `absent` (7) |
| 10 | `involvement_quote` | text | 155 | That answer, word for word | `Yes` (92); `No` (61); `N/A - The tool was developed in house` (1); `yes` (1) |
| 11 | `involvement_lines` | text | 155 | Line or lines of the parsed record holding it |  |
| 12 | `reading` | text | 162 | Reading of the supplier fields taken together | `third party` (98); `in house` (62); `conflicting` (2) |
| 13 | `suppliers` | text | 99 | Suppliers named, with spellings standardised, separated by semicolons |  |
| 14 | `supplier_types` | text | 99 | Kinds of supplier named | `company` (86); `university or research body` (4); `company; public body` (3); `public body` (3); `company; university or research body` (2); `university or research body; company` (1) |
| 15 | `supplier_count` | integer | 162 | Number of suppliers named | `0` (63); `1` (63); `2` (22); `3` (8); `4` (3); `8` (2); `5` (1) |
| 16 | `suppliers_named` | text | 99 | Suppliers as the record writes them |  |
| 17 | `supplier_quote` | text | 135 | Text of the supplier field, word for word. A cell can contain line breaks |  |
| 18 | `supplier_lines` | text | 135 | Line or lines of the parsed record holding it |  |
| 19 | `role_lines` | text | 134 | Line or lines of the parsed record describing the supplier's role |  |
| 20 | `procurement` | text | 162 | Kinds of procurement route mentioned, separated by semicolons | `framework or call-off` (37); `absent` (35); `not_applicable` (34); `framework or call-off; competition` (16); and 10 more |
| 21 | `procurement_quote` | text | 127 | Text of the procurement field, word for word |  |
| 22 | `procurement_lines` | text | 127 | Line or lines of the parsed record holding it |  |
| 23 | `note` | text | 6 | What was not taken as a supplier, and why |  |

**Codes**

- `involvement`: `yes`; `no`; `absent` (the seven records on template 1.1, which has no such field).
- `reading`: `third party` (the answer is yes, or the field is absent and a supplier is named); `in house` (the answer is no and no supplier is named, or the field is absent and the record says so); `conflicting` (the answer is no and a supplier is named).
- `procurement`: `not_applicable` (the record says so); `absent` (the record has no such field); `other` (a route that fits no listed kind).

A supplier is whoever the record names in that field: a developer, a platform, a data source or a public body. One record can name several suppliers and several routes, so their counts do not add up to 162.

## `inter_family_agreement.csv`

**Agreement between the two blind codings.** One row for each field and set of records. Measured on the codings by Anthropic Claude (Opus 5.6) and Google Gemini 4 Neon as returned, before settlement. It shows consistency between two model families and is not human validation.

94 rows, 11 columns.

| # | Column | Type | Filled | Description | Values |
|---:|---|---|---:|---|---|
| 1 | `coding` | text | 94 | Coding to which the row belongs | `evidence` (66); `core_facts` (28) |
| 2 | `records` | text | 94 | Set of records measured | `apart_36` (33); `held_out_126` (33); `held_out_108` (28) |
| 3 | `level` | text | 94 | What is compared | `all items` (28); `paired items` (28); `facts` (14); `records` (11); `derived` (7); `components` (4); `technique` (2) |
| 4 | `field` | text | 94 | Field compared |  |
| 5 | `units` | integer | 94 | Number of units compared |  |
| 6 | `same` | integer | 94 | Number of units with the same value in both codings |  |
| 7 | `exact_match_percent` | decimal | 94 | Share of units with the same value, in per cent |  |
| 8 | `alpha` | decimal | 88 | Krippendorff's α for nominal values. Empty where only one value occurs |  |
| 9 | `alpha_low` | decimal | 88 | Lower end of the 95% bootstrap interval for α |  |
| 10 | `alpha_high` | decimal | 88 | Upper end of the 95% bootstrap interval for α |  |
| 11 | `gwet_ac1` | decimal | 88 | Gwet's AC1, which is less affected when one value dominates. Empty where only one value occurs |  |

**Codes**

- `records`: `held_out_126` (evidence, records that played no part in writing the rules); `apart_36` (evidence, records that did); `held_out_108` (core facts, the records coded by both families).
- `level`, for evidence: `records` (values for the whole record); `all items` (every item in either coding, where one without a counterpart counts as a difference); `paired items` (only items found in both).
- `level`, for core facts: `records` (number of tools); `facts` (facts as coded); `derived` (values worked out from the facts); `technique` (the techniques of a tool, and the number of its components); `components` (facts about paired components).

Intervals come from 2,000 bootstrap draws of whole records. Where one value dominates, α says little, and AC1 and the exact match are the figures to read. The number of `components` agreed poorly (α = 0.508) and is used in no reported figure.

## `schema_comparison_summary.csv`

**What five registers ask about a tool.** One row for each topic: 54 topics to which 456 fields were assigned, and 4 further topics on which none of the nine versions has a field. Covers nine schema versions of five registers. One reader assigned the fields to topics. It compares forms, not the entries that bodies write in them.

58 rows, 22 columns.

| # | Column | Type | Filled | Description | Values |
|---:|---|---|---:|---|---|
| 1 | `group` | text | 58 | Group of topics | `Use` (14); `Technique` (8); `Who` (8); `Record` (7); `Data` (5); `Asked by none` (4); `Evidence` (4); `Risk` (4); `Stage` (4) |
| 2 | `topic` | text | 58 | Identifier of the topic |  |
| 3 | `label` | text | 58 | The topic in words |  |
| 4 | `current_registers_asking` | integer | 58 | Number of the five current registers with a field on the topic, as a main or second topic | `4` (14); `3` (12); `2` (11); `1` (10); `0` (6); `5` (5) |
| 5 | `ATRS4_fields` | integer | 58 | UK ATRS v4.0: number of fields whose main topic this is |  |
| 6 | `ATRS4_second_topic` | integer | 58 | UK ATRS v4.0: number of fields that touch on it as a second topic |  |
| 7 | `ATRS3_fields` | integer | 58 | UK ATRS v3.0: number of fields whose main topic this is |  |
| 8 | `ATRS3_second_topic` | integer | 58 | UK ATRS v3.0: number of fields that touch on it as a second topic |  |
| 9 | `ATRS21_fields` | integer | 58 | UK ATRS v2.1: number of fields whose main topic this is |  |
| 10 | `ATRS21_second_topic` | integer | 58 | UK ATRS v2.1: number of fields that touch on it as a second topic |  |
| 11 | `ATRS11_fields` | integer | 58 | UK ATRS v1.1: number of fields whose main topic this is |  |
| 12 | `ATRS11_second_topic` | integer | 58 | UK ATRS v1.1: number of fields that touch on it as a second topic |  |
| 13 | `US25_fields` | integer | 58 | US federal AI inventory 2025: number of fields whose main topic this is |  |
| 14 | `US25_second_topic` | integer | 58 | US federal AI inventory 2025: number of fields that touch on it as a second topic |  |
| 15 | `US24_fields` | integer | 58 | US federal AI inventory 2024: number of fields whose main topic this is |  |
| 16 | `US24_second_topic` | integer | 58 | US federal AI inventory 2024: number of fields that touch on it as a second topic |  |
| 17 | `NL_fields` | integer | 58 | Dutch algorithm register 1.0.0: number of fields whose main topic this is |  |
| 18 | `NL_second_topic` | integer | 58 | Dutch algorithm register 1.0.0: number of fields that touch on it as a second topic |  |
| 19 | `EC_fields` | integer | 58 | Eurocities standard 0.3.1: number of fields whose main topic this is |  |
| 20 | `EC_second_topic` | integer | 58 | Eurocities standard 0.3.1: number of fields that touch on it as a second topic |  |
| 21 | `EU_fields` | integer | 58 | EU Public Sector Tech Watch, September 2026: number of fields whose main topic this is |  |
| 22 | `EU_second_topic` | integer | 58 | EU Public Sector Tech Watch, September 2026: number of fields that touch on it as a second topic |  |

**Current versions:** `ATRS4`, `US25`, `NL`, `EC` and `EU`. The other four pairs of columns (`ATRS3`, `ATRS21`, `ATRS11` and `US24`) are earlier versions, and do not count towards `current_registers_asking`.

## `bibliography.csv`

**Works consulted.** One row for each work in the project's research bibliography. Metadata and identifiers only, with no full texts.

164 rows, 14 columns.

| # | Column | Type | Filled | Description | Values |
|---:|---|---|---:|---|---|
| 1 | `ref_id` | text | 164 | Identifier of the work in the bibliography |  |
| 2 | `key` | text | 164 | Citation key |  |
| 3 | `type` | text | 164 | Type of work, in BibTeX terms | `misc` (81); `article` (67); `inproceedings` (8); `incollection` (6); `book` (2) |
| 4 | `authors` | text | 164 | Authors, separated by semicolons |  |
| 5 | `year` | text | 164 | Year of publication, or `n.d.` where undated |  |
| 6 | `title` | text | 164 | Title |  |
| 7 | `container` | text | 164 | Journal, book, series or publisher |  |
| 8 | `volume` | integer | 68 | Volume |  |
| 9 | `issue` | text | 60 | Issue |  |
| 10 | `pages` | text | 78 | Pages or article number |  |
| 11 | `doi` | text | 103 | Digital object identifier, where the work has one |  |
| 12 | `url` | URL | 164 | Address of the work |  |
| 13 | `accessed` | date | 164 | Date on which the source was accessed | `2026-12-21` (75); `2026-12-14` (35); `2026-12-16` (24); `2026-12-26` (13); `2026-12-23` (11); `2026-12-24` (6) |
| 14 | `citation` | text | 164 | Full citation |  |

## `numbers.json`

The figures used in the Working Paper, the website and the README, with the counts behind them. `verify_release.py` recomputes the headline counts from the tables.

A share is given as an object with `n`, `of` and `percent`. The 16 top-level keys, in order:

| # | Key | Contents |
|---:|---|---|
| 1 | `release` | Version of the release |
| 2 | `status` | Statement that no coded figure has been validated by people |
| 3 | `review_status` | Status flag, as in the coded tables |
| 4 | `source_basis` | Source flag, as in the coded tables |
| 5 | `source` | The register, the snapshot date and the number of records |
| 6 | `coding` | The models used for the first and second coding, with dates; how differences were settled; the state of human validation |
| 7 | `body_frame` | Figures on the public bodies audited |
| 8 | `atrs_audit` | Figures on the register's structure, metadata and owners |
| 9 | `core_facts` | Figures on inclusion, the census date, technique and use. Exploratory |
| 10 | `evidence` | Figures on evidence classes, levels and findings. Exploratory |
| 11 | `suppliers` | Figures on suppliers and procurement, for five groups of records |
| 12 | `reliability` | Agreement between the two blind codings, and results on control texts |
| 13 | `schemas` | Figures from the comparison of registers |
| 14 | `pilot_outside_the_atrs` | Results of the calibration pilot on 24 public records from outside the ATRS. Not an estimate of any population |
| 15 | `bibliography` | Size of the bibliography |
| 16 | `inputs_sha256` | SHA-256 digests of the 20 source files from which the release was built. Most are held only in the research archive, and the paths are those of the archive |

Within each block:

**`source`**

- `register`: name of the register.
- `snapshot`: date of the archived copy.
- `records`: number of records.

**`coding`**

- `first`: model and dates of the first-pass coding.
- `second`: model and dates of the blind second coding.
- `settlement`: date and means of settlement.
- `human_validation`: `pending`.

**`body_frame`**

- `audited`: bodies audited.
- `audited_by_nation`: the same by nation.
- `in_scope`: bodies in scope.
- `in_scope_before_the_functional_filter`: bodies left after the listing stage.
- `excluded`: bodies left out.
- `excluded_at_listing`: left out by type of body.
- `excluded_by_functional_filter`: left out by function.
- `excluded_by_function`: the same by function.
- `strata`: for each stratum, its label, first snapshot, size and split by nation.
- `snapshots`: bodies covered by Snapshots 0.1 and 1.0.
- `in_scope_by_nation`: bodies in scope by nation.
- `note`: how nations are counted.

**`atrs_audit`**

- `records`: records in the snapshot.
- `metadata_organisations`: distinct organisations in the metadata.
- `templates`: records by template version.
- `version_labels`: records by the label they carry.
- `fields`: fields parsed, and expected fields that are absent, with reasons.
- `owner_check`: records by result of the owner comparison.
- `owner_same_as_metadata`: records whose owner is the metadata organisation (`match` only).
- `owner_outcome`: records by outcome of the join.
- `owner_on_register`: records whose owner is on the register.
- `owner_stratum`: records by the owner's stratum.
- `core_executive_bodies_with_a_record`: core executive bodies that own at least one record.

**`core_facts`**

- `records`: records.
- `tools`: tools they describe.
- `records_by_coding`: dual-coded and single-coded records.
- `result`: in, out and thin, for all records and by coding.
- `in_share`: share of records that are in.
- `clause`: records by deciding clause.
- `thin_kind`: thin records by kind.
- `census_date`: the census date.
- `counted_on_census_date`: lower and upper count, and the split by coding.
- `in_not_counted_on_census_date`: tools that are in and not counted, with reasons.
- `technique_family`: records by family, for all records, those in and those counted.
- `technique_family_by_result`: inclusion and census-date status within each family.
- `census_gap`: share counted for generative AI and for other machine learning, and the difference in percentage points.
- `uses`: records by use.
- `uses_among_in_by_family`: use by family, among tools that are in.

**`evidence`**

- `classes`: records by class.
- `class_labels`: the classes in words.
- `records`: records graded.
- `records_with_an_evaluation`: records that report an evaluation.
- `of_which_name_the_study`: those that name the study or activity behind it. Always report the two together.
- `comparative_evaluations`: records with a comparative evaluation.
- `records_with_a_level`: records with a Maryland level.
- `levels`: records by level.
- `records_above_level_1`: records above Level 1.
- `lowest_level_that_supports_a_conclusion`: 3.
- `evaluations_by_class`: evaluations by class.
- `evaluation_studies`: distinct studies.
- `evaluation_outcomes`: outcomes those studies measured.
- `direction_of_effect`: outcomes by direction.
- `direction_by_outcome`: direction by type of outcome.
- `direction_by_study_named`: direction by whether the study is named.
- `items`: evidence items by kind.
- `tests_with_a_figure`: technical tests that report a figure, and their setting.
- `records_with_an_independent_test`: records with a test by an independent party.
- `class_by_result`: class by inclusion.
- `class_by_technique_family`: class by family.
- `class_among_in_by_technique_family`: class by family, among tools that are in.
- `class_by_counted_on_census_date`: class by census-date status.

**`suppliers`**

- `all_records`: all 162 records.
- `in`: tools that are in.
- `generative_ai`: generative AI tools.
- `other_ml_in`: other machine learning tools that are in.
- `counted_on_census_date`: tools counted on the census date.
- `notes`: how to read the figures.

**`reliability`**

- `evidence_held_out_126`: agreement on evidence, for the 126 held-out records.
- `core_facts_held_out_108`: agreement on core facts, for the 108 held-out records.
- `control_texts`: each coding's score on texts and records with known answers.
- `notes`: how to read the figures.

**`schemas`**

- `fields`: fields compared.
- `registers`: registers.
- `schema_versions`: schema versions.
- `fields_by_schema`: fields in each version, and whether it is current.
- `topics`: topics to which fields were assigned.
- `asked_by_all_five_current`: topics on which all five current registers ask.
- `asked_by_none`: topics on which none does.
- `evidence_topics`: which registers ask about testing and performance.
- `definition_facts`: how many of the 16 facts needed to apply the Monitor's definition each current register asks for outright.
- `note`: limits of the comparison.

**`pilot_outside_the_atrs`**

- `notices`: the 12 procurement notices.
- `council_papers`: the 12 council papers.
- `all`: both together. `as_coded` and `definition_test` are two readings of the technique.
- `note`: limits of the pilot.

**`bibliography`**

- `works`: works.
- `with_a_doi`: works with a DOI.

Each supplier group holds the number of records, the readings, the third-party share, the answers on involvement, the number of records that name a supplier, the number of distinct suppliers, those named in two records or more, and the procurement routes of third-party records. The keys of the two agreement blocks have the form `level: field`, as in `inter_family_agreement.csv`.

## `explorer-records.json`

The website also uses [`docs/data/explorer-records.json`](docs/data/explorer-records.json), which holds one entry for each of the 162 records. It repeats the values of the record-level tables and adds, for the main core facts, the quote and lines on which each value rests, and the SHA-256 digest of the archived record.
