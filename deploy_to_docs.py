#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
deploy_to_docs.py — Copia el contenido de /site a /docs para GitHub Pages (main/docs).
Uso:
    python deploy_to_docs.py --source site --target docs
"""
import argparse, pathlib, shutil, os

def copy_tree(src: pathlib.Path, dst: pathlib.Path):
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default="site")
    ap.add_argument("--target", default="docs")
    args = ap.parse_args()

    src = pathlib.Path(args.source).resolve()
    dst = pathlib.Path(args.target).resolve()
    if not src.exists():
        raise SystemExit(f"No existe carpeta {src}. Generá primero con generate_site.py")

    copy_tree(src, dst)
    # .nojekyll evita que GitHub Pages procese con Jekyll
    (dst / ".nojekyll").write_text("", encoding="utf-8")
    print(f"[OK] Copiado {src} -> {dst} (con .nojekyll). Subí esta carpeta al repo (main/docs).")

if __name__ == "__main__":
    main()
