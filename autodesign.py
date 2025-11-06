#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
autodesign.py — Rota automáticamente el tema y variantes de layout.
- Cambia de paleta 1 vez por semana (según fecha ISO week)
- Alterna layout (grid-3, grid-2, compact) para portada
- Genera design_config.json y un log de cambios
Uso:
    python autodesign.py
"""
import json, datetime, pathlib, random

ROOT = pathlib.Path(__file__).parent.resolve()
CFG = ROOT / "design_config.json"
LOG = ROOT / "design_log.csv"

PALETTES = ["mint","ocean","rose","amber","violet"]
LAYOUTS = ["grid-3","grid-2","compact"]

def pick_theme(now):
    week_index = int(now.strftime("%G%V"))  # año ISO + semana
    return PALETTES[week_index % len(PALETTES)]

def pick_layout(now):
    day_index = now.timetuple().tm_yday
    return LAYOUTS[day_index % len(LAYOUTS)]

def main():
    now = datetime.datetime.now()
    cfg = {"hero": True, "toc": True}
    cfg["theme"] = pick_theme(now)
    cfg["layout"] = pick_layout(now)

    CFG.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
    if not LOG.exists():
        LOG.write_text("timestamp,theme,layout\n", encoding="utf-8")
    with LOG.open("a", encoding="utf-8") as f:
        f.write(f"{now.isoformat()},{cfg['theme']},{cfg['layout']}\n")
    print(f"[OK] autodesign -> theme={cfg['theme']} layout={cfg['layout']}")

if __name__ == "__main__":
    main()
