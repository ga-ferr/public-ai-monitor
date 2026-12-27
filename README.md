# Public AI Monitor (`v0.1-alpha`)

An independent, method-transparent account of how AI is used across UK public services, and of the public evidence that each tool works.

This first release sets out the method and applies it to every record published under the UK Algorithmic Transparency Recording Standard (ATRS) on GOV.UK as of 13 December 2026: 162 records, describing 164 tools. It contains nine open data tables, a Working Paper, a record explorer, and a script that recomputes the headline figures from the released files.

[Website](https://ga-ferr.github.io/public-ai-monitor/) · [Record explorer](https://ga-ferr.github.io/public-ai-monitor/explorer.html) · [Working Paper (PDF)](paper/PAIM-v0.1-alpha-Working-Paper.pdf) · [Data dictionary](DATA_DICTIONARY.md) · [Discussions](https://github.com/ga-ferr/public-ai-monitor/discussions) · [Issues](https://github.com/ga-ferr/public-ai-monitor/issues)

> [!IMPORTANT]
> **Status: exploratory, and before any right of reply.**
>
> - **Exploratory.** Inclusion, use and evidence values come from automated text coding. No coded figure has been validated by people.
> - **Pre-right-of-reply** (`review_status: pre_right_of_reply`). No public body has yet reviewed how its tools are classified.
> - **Published text only** (`source_basis: published_atrs_2026-12-13`). The coding rests on what each ATRS record said on 13 December 2026. Evidence published elsewhere, or held internally, is not captured.
> - **A grade describes the public evidence for a tool.** It is never a judgement of the body that published the record.

## Headline findings

Every figure below is in [`numbers.json`](numbers.json), in the block named after each finding. Findings 1 and 2, and the supplier figures in finding 5, are read by rule from official lists and parsed records. Findings 3 and 4 rest on automated coding, apart from the comparison of register forms, and are exploratory.

1. **Few core executive bodies own a record.** Of 1,241 UK public bodies audited, 697 are in scope under one set of rules for all four nations. Of the 119 core executive bodies among them, 31 (26.1%) own at least one ATRS record. (`body_frame`, `atrs_audit`)
2. **The register's metadata needs reconciling before use.** In 72 of 162 records (44.4%), the owner named in the record is the GOV.UK organisation given in its metadata. A further 13 match a body outside GOV.UK's list of organisations, and 3 differ only in spelling. Matching on the named owner joins 152 records (93.8%) to a body on the Monitor's register. (`atrs_audit`)
3. **About two-thirds of the records describe AI, and generative AI tools are less often live.** Under the Monitor's definition 111 of 162 records (68.5%) are in, 47 are out and 4 are too thin to classify. On the census date 86 count as in pilot, beta or production (range 86 to 87): 38 of 56 generative AI tools (67.9%), against 43 of 49 using other machine learning (87.8%). (`core_facts`)
   - **Coding provenance.** 108 records were coded blind by two model families and settled (76 in, 29 out, 3 thin; 64 counted). The other 54 were single-coded (35 in, 18 out, 1 thin; 22 counted).
   - **Use in individual cases.** 58 of the 111 are used in handling the case of a party known to the body (`party`). A party can be an individual, household, organisation, premises or place.
4. **No record reports an evaluation strong enough to support a causal conclusion.** Of 162 records, 11 report an evaluation and 5 of those name the study or activity behind it. Ten of the evaluations are comparative. All ten sit at Level 1 of the Maryland Scientific Methods Scale and 0 sit above it; Level 3 is the minimum that supports a causal conclusion. Of the 14 outcomes reported, 10 are favourable, 2 mixed and 1 unfavourable, and 1 has no stated result. None of the five public-sector registers compared asks for a measured effect in its current form. (`evidence`, `schemas`)
5. **External suppliers are involved in three-fifths of the records.** Third parties are involved in 98 of 162 records (60.5%), and 99 records name 120 distinct suppliers. (`suppliers`)
   - **Agreement between the two model families.** On held-out records, Krippendorff's α is 0.956 for AI inclusion (95% interval 0.891 to 1.000; 108 records) and 0.871 for evidence class (0.765 to 0.955; 126 records). It is weaker for test setting (0.657) and for how outcomes were measured (0.616). This is not human validation. (`reliability`)

## Verify the release

The check needs Python 3 and nothing outside its standard library.

```bash
git clone https://github.com/ga-ferr/public-ai-monitor.git
cd public-ai-monitor
python3 -I -X utf8 production/pipeline/release_v01_alpha/verify_release.py
```

On Windows, use `python` or `py` in place of `python3`. The script prints one line for each of six parts and exits with code 0 when all agree:

| Part | What is recomputed |
|---|---|
| `hashes` | The SHA-256 digest of each of the nine tables |
| `records` | The same 162 records, in the same order, in the four record-level tables |
| `status` | The two status flags on every coded row and in `numbers.json` |
| `grades` | The evidence class, level, direction and counts of each record, from its evidence items |
| `agreement` | Krippendorff's α, its bootstrap interval and Gwet's AC1, on fields whose blind codes are released |
| `figures` | The headline counts in `numbers.json`, from the tables |

The script shows that the released files agree with each other. It does not test whether a record was coded correctly. For that, compare the quotes in the evidence and supplier tables with the records on GOV.UK, bearing in mind that a live record may have changed since 13 December 2026.

## What is in the repository

| Path | Contents |
|---|---|
| [`data/`](data/) | Nine CSV tables and their SHA-256 manifest |
| [`numbers.json`](numbers.json) | The figures behind the findings, with their counts |
| [`DATA_DICTIONARY.md`](DATA_DICTIONARY.md) | Every table and column explained |
| [`paper/`](paper/) | The Working Paper, as PDF and Markdown |
| [`charts/`](charts/) | Six charts in SVG |
| [`production/`](production/) | The verification script and the modules it uses |
| [`docs/`](docs/) | The website, served by GitHub Pages, with its own copies of the data, charts and paper |
| [`SHA256SUMS.txt`](SHA256SUMS.txt) | Digests of the data, `numbers.json` and the scripts |
| [`CITATION.cff`](CITATION.cff), [`LICENSE`](LICENSE) | Citation metadata and licence terms |

## How the records were coded

- **By rule.** Scripts parsed the records, reconciled the owners, extracted the suppliers, computed the grades and calculated the agreement statistics.
- **First-pass coding** was performed using Anthropic Claude (Opus 5.6) on 26 and 27 December 2026, on all 162 records.
- **Independent blind second coding** was performed using Google Gemini 4 Neon: the evidence of all 162 records on 26 December 2026, and the core facts of 108 held-out records on 27 December 2026.
- **Settlement.** Differences were settled against the archived records on 27 December 2026, with both codings in view, by the same automated model family as the first-pass coding. That is a limitation, and the main reason why human validation is needed.

This disclosure follows the position of the Committee on Publication Ethics (COPE): the models are instruments, and the named author is responsible for the work. Sections 5 and A.2 of the Working Paper give the full account, including control texts and limits.

## Release cadence

The Monitor publishes frozen, dated and versioned snapshots, never rolling updates. The data in `v0.1-alpha` will not be edited after release. Accepted corrections are logged publicly and enter a later version.

| Release | Scope |
|---|---|
| **`v0.1-alpha`** (this release) | Method, and an exploratory baseline of the 162 published ATRS records |
| **Snapshot `0.1`** | 119 core executive bodies and all published ATRS records, with Freedom of Information requests and a formal right of reply |
| **Snapshot `1.0`** | All 697 bodies in scope, with a sample coded by people |

## Feedback and corrections

The release is open for consultation. Section 7.3 of the Working Paper sets out five questions, which are also pinned in [Discussions](https://github.com/ga-ferr/public-ai-monitor/discussions). To report an error, open an [issue](https://github.com/ga-ferr/public-ai-monitor/issues) with the `record_id`, the value in question and a link to a public source.

## Institutional position

The Public AI Monitor is an independent research project led by Gabriele Ferretti at the London School of Economics and Political Science (MPA in Data Science for Public Policy). It is independent of UK government departments, and is not formally endorsed by the LSE Data Science Institute or any public authority.

## Citation and licence

> Ferretti, G. (2026). *The Public AI Monitor (v0.1-alpha): Methodology and Exploratory Audit of the UK Algorithmic Transparency Recording Standard*. Pre-release consultation draft, December 2026. https://github.com/ga-ferr/public-ai-monitor

DOI: to be assigned by Zenodo when the tagged release is archived. Until then, please cite the version (`v0.1-alpha`) and the repository address.

- **Code** under `production/`: MIT License.
- **Data, charts, website and Working Paper:** Creative Commons Attribution 4.0 International (CC BY 4.0).

Passages quoted from public records remain the copyright of their publishers. [`LICENSE`](LICENSE) has the full terms.
