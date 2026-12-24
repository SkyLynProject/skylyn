# SkyLyn Development Skill 0.5.0

Start with SKILL.md and references/QUICK-REFERENCE.md. This is a development navigation package, not a runtime layer, SDK, or frozen specification. Source authority remains the actual SkyLyn architecture repository and the domain implementation. Version 0.3.1 reviews and corrects 0.3.0, which added routes ENG-05–ENG-14 and cases C13–C16 pointing to `docs/research/工程化参考.md`; the Rust `skylyn-tools::regression` helper was reported unit-tested in the original candidate; corrected Rust checks are BLOCKED pending rerun.

## Use
- In the main repository, use the directory skills/skylyn-development directly.
- The .skill export is a ZIP containing a skylyn-development directory. If the client's Skill import format differs, unzip and point its project-level skill loader or AGENTS.md to SKILL.md. No automatic client installation is claimed.
- Domain projects should merge the short snippet in assets/adoption.md into their existing AGENTS.md and pin the architecture source and skill revision.
- Prefer the actual pinned architecture repository (--repo). The export contains a fixed subset of original source documents in references/source-snapshot for offline reading only; some links outside that subset require the real repository. It does not prove parity with newer or domain-local files.
- From this directory, run python scripts/knowledge.py --repo <architecture-root> lookup "资源池 预约", or omit --repo when using the explicit bundled snapshot.
- Run python scripts/knowledge.py validate and python -m unittest discover -s tests -v. These only check navigation and teaching models.
- Maintain via references/maintenance.md. Refresh derived files only after checking the actual sources; do not use a stale export as the canonical editing location.

The original documentation and its notices retain their applicable licenses. New working materials are subject to the repository's applicable licensing policy and maintainer review. The portable export preserves relevant original notices; it does not relicense historical documents. Do not redistribute restricted domain evidence or private conversations.

Chinese detailed guidance, English short navigation; no full bilingual parity claimed.

Version 0.4.0 adds DR-002 development direction, seven research routes and 24 host scenario designs (all UNTESTED), plus [ownership, policy and module development checklist](references/delegation-and-l0.md). No change to frozen v2.0.

Version 0.4.1 integrates D06–D08, adds five scenario designs (29 DR-002 / 52 total), and retains 48 routes. Use actual native conflict domains, multiple traceable semantic views and direct or composed persistent Tasks without mandatory policy authoring. All real-host designs remain UNTESTED.

Version 0.5.0 provides decision reuse: 134 indexed answers/limits/open pointers, aliases and related route mapping, exact-ID and lexical lookup, source drift checks, generated Markdown fallback and adoption template. Canonical source rows remain authoritative within their own status. See the [workflow](../../docs/research/DECISION-WORKFLOW.md).
