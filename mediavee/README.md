# mediavee overlay

Mediavee's CPA reads its model catalog from this fork's `catalog` branch:
`https://raw.githubusercontent.com/mediavee/cpa-models/catalog/models.json` (CPA `models.catalog`).

That file is upstream's `models.json` plus the entries of `overlay.json` upstream does not list yet,
built by `build_catalog.py`. Every hour the `catalog` workflow reads `models.json` from the tip of
`router-for-me/models`, rebuilds the catalog and pushes it when it changed. It never writes to `main`, whose own
copy of `models.json` is not used. Models Anthropic has retired are left out (`RETIRED` in `build_catalog.py`).

The overlay holds Muse Wonder Full, which Meta serves to Muse Code Power and Maximum subscriptions but
upstream does not list, and GPT-6.3 Astra for the paid Codex plans until upstream adds it; it copies
upstream's GPT-6.2 Astra parameters, without the web search flag no evidence backs yet. Claude Opus 5.6 and
Sonnet 5.6 copy their 5.5 entries ahead of their release: Claude Code 2.1.354 names them and sends them the same
request shape as 5.5. Remove an entry once upstream lists it; until then upstream's entry already wins.
