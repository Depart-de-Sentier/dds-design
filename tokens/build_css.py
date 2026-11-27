"""Generate tokens/dds-tokens.css from tokens/tokens.json.

Usage: python tokens/build_css.py
Only web groups are exported (print and slide tokens are for Office templates).
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
WEB_GROUPS = ["color", "font", "text", "leading", "tracking", "space", "radius", "shadow", "transition", "layout"]

# Names used by the current website stylesheet (dds.css), kept so it can migrate without breaking.
LEGACY_ALIASES = {
    "--color-dark-green": "var(--color-primary)",
    "--color-beige": "var(--color-surface)",
    "--color-sage": "var(--color-accent)",
    "--color-charcoal": "var(--color-text)",
}


def flatten(node, prefix):
    for key, val in node.items():
        if key.startswith("$"):
            continue
        name = f"{prefix}-{key}"
        if isinstance(val, dict) and "$value" in val:
            v = val["$value"]
            if isinstance(v, list):
                v = ", ".join(f"'{x}'" if " " in x or x == "Nunito" else x for x in v)
            yield name, str(v)
        elif isinstance(val, dict):
            yield from flatten(val, name)


def main():
    tokens = json.loads((HERE / "tokens.json").read_text(encoding="utf-8"))
    lines = [
        "/* Départ de Sentier design tokens. GENERATED from tokens/tokens.json by tokens/build_css.py. Do not edit by hand. */",
        "@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@300;400;600;700&display=swap');",
        "",
        ":root {",
    ]
    for group in WEB_GROUPS:
        lines.append(f"  /* {group} */")
        for name, value in flatten(tokens[group], f"-{'-'}{group}".replace("---", "--")):
            name = name.replace("--font-family-", "--font-").replace("--font-weight-", "--weight-")
            name = name.replace("-default", "")
            lines.append(f"  {name}: {value};")
    lines.append("  /* legacy aliases (dds.css) */")
    for k, v in LEGACY_ALIASES.items():
        lines.append(f"  {k}: {v};")
    lines.append("}")
    (HERE / "dds-tokens.css").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrote tokens/dds-tokens.css")


if __name__ == "__main__":
    main()
