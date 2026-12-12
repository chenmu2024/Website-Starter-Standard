# Build Intake Contract

**Purpose:** convert approved *what/why/keywords* research into protected engineering inputs. This is the **only required bridge**; research and engineering must not become competing sources of truth.

## Research source

- **New free ad-supported Google SEO tool or major pivot into that model** — use [Traffic-Site-Playbook](https://github.com/chenmu2024/Traffic-Site-Playbook). Link the approved `GO` entry in `data/decisions.csv` and its evidence at the source commit SHA. Carry over the approved market, keywords, core tool outputs and cost cap. Keep the Playbook's existing domain-purchase requirements and pending statuses. An owner-authorized exception can be recorded under the existing exception rule below.
- **Other opportunities, paid SaaS features and existing-site SEO expansion** — use the [gefei-seo research handoff](https://github.com/chenmu2024/gefei-seo/blob/main/contracts/RESEARCH-TO-BUILD.md) within the owner-approved scope. A new independent site using the free ad-supported Google SEO model follows the first route.

## Ownership

| Assigned research source (decides) | Website Starter (implements and tests) |
|---|---|
| Target user and market/language | Product architecture and user flows |
| Real non-brand query and keyword/intent evidence | Concrete routes, SSG/SSR, metadata, canonical, sitemap, hreflang |
| Page-level SERP opportunity and differentiation | UI/UX, design tokens, responsive behavior, accessibility |
| Monetization hypothesis, approved fixed cost cap | Core tool correctness, mobile performance, animations, error states |
| GO/TEST/HOLD/REJECT and owner-approved scope | Unit/e2e/visual checks, technical SEO audits, deployment and monitoring |

## Intake fields

- **Source**: research repo path / immutable commit SHA (or owner-supplied signed research document).
- **Decision**: GO / TEST / HOLD / REJECT; scope of authorization and approver/date.
- **Target market**: country, local language, key user job, monetization mode.
- **Approved keywords**: exact strings and one intent→canonical destination; known/unknown Volume/KD/CPC with source/checked date.
- **Why it can compete**: grounded SERP URLs, differentiation and disconfirming facts; engineering does not redo these estimates.
- **Must-have feature output**: precise user inputs/outputs, validated constraints, distinctive functionality.
- **Cost and policy boundaries**: domain-only default recurring cost, no unapproved paid AI/API/server/database; copyright, privacy and local regulations.
- **Protected existing assets**: URLs, titles, canonical behavior, rankings baseline, functional logic and current branding.
- **Evidence/launch goals**: measurable post-launch Google queries, user task success, conversion/revenue; unknowns explicitly `UNVERIFIED`.

## Acceptance and escalation

1. **GO + approved** → engineering may implement exactly the agreed scope.
2. **TEST + approved** → implement only the named smallest test. A TEST is not permission to build the full production site.
3. **HOLD / REJECT / PENDING / NO_GO / unapproved** → do not begin speculative full-site construction; ask for decision or return missing evidence to the assigned research source.
4. **Existing approved site maintenance / bug, indexation, or UI fixes** → no fresh commercial research required; inspect code and protected assets, fix within existing authorized scope.
5. **Direct user override** → if owner explicitly requests work despite missing research, record it as an approved exception and state unknown SEO outcomes. No hidden guessing.
6. **Technical infeasibility or changing keyword/URL/market** → report exact conflict and request owner decision instead of silently substituting requirements.

## Release implementation

After approval, fill `SEO-GEO-PROJECT-BRIEF.md` with copied keyword/source/intents. Derive UI from `DESIGN.md` and `TASTE-UI-PROTOCOL.md`. Implement/verify technical SEO with `SEO-GEO-QUALITY-GATE.md` and `TECHNICAL-SEO-IMPLEMENTATION.md`; capture real execution status in `SEO-GEO-RELEASE-EVIDENCE.md` and `UI-RELEASE-EVIDENCE.md`; release only when `QA-CHECKLIST.md` passes applicable critical gates.

**No rankings are guaranteed.** Passing an engineering gate proves a check ran, not search engine inclusion or traffic.


## Competitor backlink intake (2026-12-10)

For every approved GO website, initiate the [Backlink Intake Contract](https://github.com/chenmu2024/Website-Backlink-Engine/blob/main/standards/BACKLINK-INTAKE.md). Reuse verified competitor evidence; request only missing raw Semrush Backlinks exports for a default 3–5 confirmed competitors, prioritizing successful newer entrants. Preserve role, exact tool URLs, report scope/date and coverage. Derive cite-worthy functions, original reproducible examples, methods and canonical target URLs from actual citations, not copied content. Register a site ID and hand off launch acceptance evidence to Website-Backlink-Engine. After upstream source and target screening generate private plans/<site_id>/backlink-plan.json for Dot review; missing reports remain awaiting_reports/partial, never fabricated. Missing backlink data alone does not block an otherwise compliant release. All original quality gates and external publication authorization remain unchanged.

## Independent backlink promotion readiness (V1.6)
V1.7: keep the promotion quality checklist as an independent site-maintenance activity, not a prerequisite for already screened individual submissions. See [SUBMISSION-HANDOFF.md](https://github.com/chenmu2024/Website-Backlink-Engine/blob/main/standards/SUBMISSION-HANDOFF.md). Existing release gates remain unchanged. Actual channel rules and historical deduplication remain applicable.

V1.7 supersedes any previous requirement to complete site acceptance before executing an already screened submission. Dot does not repeat the researcher's screening or site review.

## 全球市场研究交接（Traffic-Site-Playbook v2.7，2026-12-12）

新项目沿用 [Traffic-Site-Playbook](https://github.com/chenmu2024/Traffic-Site-Playbook) 的唯一研究批准来源。已有 GO 交接中明确目标国家、主要语言、真实当地工具任务及批准关键词；已有计算引擎可复用，但本地化必须覆盖当地专业术语、单位、货币、数字/日期格式、示例、适用规范及本地 SEO/GEO。根据批准范围评估现有同域语言路径与独立站，不盲目批量翻译。沿用现有国际 SEO、计算质量、风险型发布规则及合法广告要求。此处不新增审批、门禁、交接文件、收费 API 或定时任务，不重新验证已批准的商业证据，不自动迁移存量站。
