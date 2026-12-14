# Hair Dryer Lab project instructions

Read `PROJECT-RULES.md`, `PRODUCT.md` and `DESIGN.md` before changing this site.

- Follow the latest user instruction, then the dated decisions in PROJECT-RULES.md. Historical brand/SOP examples do not override them.
- Use the installed Impeccable plugin 4.13.8 for frontend work. The separate global 4.12.0 installation is not this project's design authority. Read the relevant playbook and verify actual browser rendering.
- Create an isolated `codex/` branch from the intended baseline; never reset or overwrite unrelated work.
- Draft truth is `deliverables/drafts/*.mdx`. Synchronize using `_scripts/sync_content.py`; do not independently edit generated content or dist HTML.
- Do not invent tests, credentials, review evidence, fresh prices, warranty or exact model compatibility. Explicit unknowns are valid outcomes.
- Preserve URLs, primary keyword mappings, merchant URLs and attribution parameters. Metadata/schema changes require a scoped record and comparison.
- `pnpm --dir site build:strict` is necessary but insufficient: run the published-HTML gate and relevant browser interactions, and record real results in DESIGN-QA.md.
- Do not label old screenshots or earlier phase scores as validation of a later commit.
- Deployment, GA4 account changes, external communications and new paid research require applicable user authorization. A local optimization request does not authorize publishing.

