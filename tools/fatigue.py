"""List OEML fatigue curves or emit one FieldCraft development command."""
import argparse
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CURVES = json.loads((ROOT / "data/fatigue.json").read_text(encoding="utf-8"))


def attach(key, material, unit):
    """Return one command. Retain the accompanying source credits on reuse."""
    if not material.strip():
        raise ValueError("An existing material name is required")
    scale = {"MPa": 1, "Pa": 1e6}[unit]
    law = copy.deepcopy(CURVES[key]["fatigue"])
    curve = law["curve"]
    if curve["type"] == "basquin":
        curve["coefficient"] *= scale
    elif curve["type"] == "table":
        for point in curve["points"]:
            point["amplitude"] *= scale
    else:
        raise ValueError("Unsupported curve type")
    return {"command": "model.material.fatigue",
            "params": {"name": material, "fatigue": law}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--curve", choices=CURVES)
    parser.add_argument("--material")
    parser.add_argument("--unit", choices=["MPa", "Pa"])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not any(vars(args).values()):
        for key, card in CURVES.items():
            print(key, card["state"])
        return
    if not all(vars(args).values()) or not args.material.strip():
        parser.error("Supply --curve, --material, --unit and --output together")
    command = attach(args.curve, args.material, args.unit)
    try:
        with args.output.open("x", encoding="utf-8") as file:
            json.dump([command], file, indent=2, allow_nan=False)
            file.write("\n")
    except FileExistsError:
        parser.error("Choose an unused output path")
    print("Keep the CC BY 4.0 credits in docs/FATIGUE.md with this export.")


if __name__ == "__main__":
    main()
