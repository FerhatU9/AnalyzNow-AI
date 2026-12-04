# AnalyzNow AI — Development Roadmap

This roadmap distinguishes **locally verified work** from work still under development. Acceptance requires a repeatable run, passing relevant tests, reviewed changes and an accurate description of limitations.

| Workstream | Current result | Next acceptance gate |
| --- | --- | --- |
| Environment and tooling | Python, Node.js, Docker, VS Code and Git configured locally | Synthetic demonstration reproduced from a separate clean checkout; keep release setup instructions current |
| Historical data ingestion | Four EPL seasons restored to local PostgreSQL (1,520 results); separate five-season OpenFootball snapshot used for later-season research | Fresh-download 2024/25 and 2025/26 research checks reproduced; retain provenance and review rights before any wider data redistribution |
| Forecasting baseline | Poisson walk-forward model retained for application forecasts; Elo and 50/50 ensemble benchmarked on 2024/25 and frozen-config 2025/26 results (380 each) merged via PR #8 | Preserve historical reproducibility evidence; do not promote ensemble without convincing validation |
| PostgreSQL integration | Renamed local PostgreSQL database restored from backup with 1,520 matches confirmed | Re-run database-dependent tests and verify FastAPI and frontend against the migrated database |
| API and dashboard | Synthetic forecasting and dataset-aware team selectors; Model Quality dashboard merged in PR #8; forecast freshness/coverage and Data Health dashboard merged in PR #9. Local browser tests verified the forecast warning, Data Health display and backend-unavailable error; 88 local Python tests and six PR CI/security jobs passed | Maintain stable warnings and test coverage; do not claim updated PR #9 clean-checkout browser testing |
| Market data | On-demand EPL odds endpoint and margin normalization; separate market-dashboard feature is draft PR #5 (not merged) | Verify integration, error handling and provider licensing before any merge or public exposure |
| Model-versus-market comparison | Not implemented | Exact fixture matching and point-in-time data alignment |
| GitHub and CI | Repository public; GitHub Pages showcase verified; Docker PR #14, browser testing PR #15, observability PR #16, Azure preparation PR #17, Pages PR #18 and live-site documentation PR #19 merged | Keep automated checks passing and review public branches, security and source/data licensing as development continues |
| Verified news and RAG | Not implemented | Source licensing, fact verification and retrieval benchmark |
| AI match analysis | Not implemented | Grounded summaries with audited citations and fixed model probabilities |
| Deployment and operations | Not implemented | Authentication, security, monitoring, backups and licensing review |

## Documentation updates at each milestone

Every completed milestone is accompanied by documentation changes in the same pull request. Update the main README for user-visible features and setup, architecture notes for component or API changes, data documentation for source/schema changes, and this roadmap for verified status and outstanding work. Record test results and limitations without calling unverified work complete. See [Contribution Standards](../CONTRIBUTING.md).

## Container integration

- **Merged in PR #14:** separate synthetic demonstration Compose project, FastAPI and Next.js Docker images, guarded database seeder, environment-configurable PostgreSQL connections and GitHub Actions container verification.
- **Verified 2026-11-24:** Docker images built; isolated PostgreSQL initialized; FastAPI and Next.js became healthy; GitHub Actions container integration and developer-local synthetic HTTP verification passed. The existing historical-data Compose project and its volumes were left untouched. This establishes reproducible local container behavior, not production readiness.
- **Next:** Azure full-stack deployment only after subscription/cost approval and remote testing, followed by a source-grounded LangGraph analysis workflow.

## GitHub Pages portfolio showcase

- **Merged in PR #18:** interactive static forecasting website with six fictional clubs, 100 published synthetic results, independent-Poisson probabilities, responsive design and source/data limitations clearly disclosed.
- **Completed 2026-11-24:** JavaScript syntax and browser/Python model parity checks passed; CI and security checks passed; GitHub Pages was published from `main /docs`. The owner provided browser screenshots confirming the live homepage, fictional forecast lab, probability output and other showcase sections.
- **Hosting boundary:** GitHub Pages does not operate the Python API, PostgreSQL or Next.js service. The separate Azure Container Apps deployment remains optional for a future hosted full-stack demo.

## Azure portfolio website

- **Prepared in PR #17:** two publicly readable GitHub Container Registry images (tag `sha-2c70c5147db9`), Azure CLI script requiring explicit cost confirmation, a proposed internal FastAPI service and public Next.js website using only fictional data. No Azure service has been verified as deployed.
- **Azure acceptance pending:** subscription and cost-budget review, actual resource provisioning, private-API network validation, live Next.js/forecast API testing and verification of any Azure hostname. **GitHub Pages is already live; Azure is not.**
- **Public-demo safeguard:** `ANALYZNOW_PUBLIC_DEMO=1` disables bookmaker odds retrieval; hosted backend uses the committed synthetic CSV rather than private external or historical data.

## API observability

- **Merged in PR #16:** generated per-request correlation IDs, route-only JSON access logs, local opt-in OpenTelemetry spans and privacy-oriented tests.
- **Verified:** standard CI, dependency/security audits, container integration and Chromium browser workflows passed for the merged observability PR.
- **After publication:** connect safe telemetry to Azure monitoring only after reviewing access control, retention, costs and privacy. This local instrumentation is not a hosted monitoring product.

## Browser testing

- **Locally verified 2026-11-24:** Four Chromium Playwright tests passed against the isolated Docker application for forecast generation, two backend-failure scenarios, and Data Health/Model Quality navigation.
- **Verified in PR #15:** GitHub Actions Chromium browser workflow passed on the merge-reviewed head; no broader browser compatibility or accessibility compliance is claimed.
- **Following milestone:** explicitly approved Azure hosting and evidence-grounded LangGraph workflows.

## Immediate development priorities

1. Keep the public GitHub Pages demo and README accurate; retain clear separation from the locally tested full-stack application.
2. Review public branches, history, Actions artifacts, data provenance and provider rights as an ongoing security responsibility, including unfinished PR #5.
3. Configure an Azure subscription and spending safeguards before creating any cloud resources; verify actual hosted endpoints before claiming Azure is live.
4. Add targeted accessibility and performance tests; expand browser coverage only when new functionality demands it.
5. Develop time-aligned market/model comparisons only after obtaining appropriately licensed historical odds snapshots.

## Future research and engineering

- Investigate calibration and stability of the evaluated Elo/Poisson ensemble; consider Dixon–Coles and xG only with robust out-of-sample evidence and appropriate data rights.
- Add verified team news, player availability and contextual match intelligence.
- Implement time-aware RAG, LangGraph-based research orchestration and source-grounded reports.
- Add monitoring, model tracking, rate limits, authentication and secure hosting.
- Evaluate public usability and commercial licensing only after legal, data-security and reliability reviews.

## Project readiness

The repository has reached its **public portfolio milestone** with a verified GitHub Pages showcase and reproducible local Docker workflow. See [Public Release Checklist](PUBLIC_RELEASE_CHECKLIST.md) for historical evidence and residual security/data-rights caveats. This is not a public production forecasting service or a validated betting product. Azure full-stack hosting and LangGraph research workflows are subsequent milestones.
