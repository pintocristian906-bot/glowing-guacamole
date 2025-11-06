#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
auto_pipeline.py — pipeline automático:
1) Obtiene tendencias y genera 'topics_auto.csv'
2) Genera el sitio estático con 'generate_site.py'
Uso:
    python auto_pipeline.py --site-name "Tu Marca" --base-url "https://tusitio.com" --limit 80
Opcional: --push (si ya tenés repo git inicializado y remoto configurado)
"""
import argparse, subprocess, sys, pathlib

ROOT = pathlib.Path(__file__).parent.resolve()

def run(cmd:list, check=True):
    print("[CMD]", " ".join(cmd))
    r = subprocess.run(cmd, check=check)
    return r.returncode

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site-name", required=True)
    ap.add_argument("--base-url", required=True)
    ap.add_argument("--limit", type=int, default=80)
    ap.add_argument("--push", action="store_true", help="git add/commit/push luego de generar")
    args = ap.parse_args()

    topics_path = ROOT/"topics_auto.csv"
    run([sys.executable, str(ROOT/"auto_topics.py"), "--out", str(topics_path), "--limit", str(args.limit)])
    run([sys.executable, str(ROOT/"generate_site.py"), "--site-name", args.site_name if hasattr(args, "site-name") else args.site_name, "--base-url", args.base_url, "--topics", str(topics_path)])

    if args.push:
        # Asume repo git ya inicializado, remoto configurado y Pages/Netlify apuntando
        run(["git", "add", "-A"], check=False)
        run(["git", "commit", "-m", "auto: actualizar sitio programático"], check=False)
        run(["git", "push"], check=False)

if __name__ == "__main__":
    main()
