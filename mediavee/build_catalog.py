"""Writes CPA's model catalog: upstream's models.json plus the overlay's entries upstream lacks.

Usage: python3 mediavee/build_catalog.py <upstream models.json> <overlay.json> <output>
An overlay entry whose id upstream already lists is skipped, so upstream's own entry wins once it lands.
RETIRED models are left out.
"""

import json
import sys

# Their provider answers 404 for them. CPA checks an account with its first model without thinking, which was one of
# these, and the 404 marked healthy accounts in error for 12 hours.
RETIRED = {"claude-3-5-haiku-20241022", "grok-build-0.1"}


def build(upstream: dict, overlay: dict) -> dict:
    out = dict(upstream)
    for section, entries in overlay.items():
        models = list(out.get(section, []))
        known = {m["id"] for m in models}
        models += [e for e in entries if e["id"] not in known]
        out[section] = models
    for section, models in out.items():
        if isinstance(models, list):
            out[section] = [m for m in models if m.get("id") not in RETIRED]
    return out


def main() -> None:
    upstream_path, overlay_path, output_path = sys.argv[1:4]
    with open(upstream_path) as f:
        upstream = json.load(f)
    with open(overlay_path) as f:
        overlay = json.load(f)
    with open(output_path, "w") as f:
        json.dump(build(upstream, overlay), f, indent=2, ensure_ascii=False)
        f.write("\n")


if __name__ == "__main__":
    main()
