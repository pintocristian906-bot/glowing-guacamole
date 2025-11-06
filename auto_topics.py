#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
auto_topics.py — Genera un CSV de temas a partir de tendencias (Google Trends) para Argentina (es-419).
Requiere: pytrends
Uso:
    python auto_topics.py --out topics_auto.csv --geo AR --limit 80
"""
import argparse, csv, time, random, re
from datetime import datetime, timedelta
from pytrends.request import TrendReq

CATS = [
    ("Tecnología / IA", r"(ia|inteligencia|chatgpt|openai|modelo|agente|prompt|python|automatiza|app|software|herramienta)"),
    ("Finanzas personales", r"(dólar|inflación|plazo fijo|presupuesto|ahorro|tarjeta|impuesto|afip|cuenta)"),
    ("Seguros", r"(seguro|cobertura|póliza)"),
    ("Cripto y Trading", r"(bitcoin|btc|cripto|binance|trading|futuros|bybit|usdt|ether|ethereum|solana|precio)"),
    ("Salud y Fitness", r"(rutina|gimnasio|salud|dieta|proteína|entrenamiento|cardio)"),
    ("Educación Online", r"(curso|estudiar|clase|examen|aprender|tutorial)"),
    ("Marketing Digital", r"(seo|redes|tiktok|instagram|anuncio|ads|afiliados|email)"),
    ("Viajes y Alojamiento", r"(vuelo|hotel|alojamiento|visa|pasaporte|viaje|aeropuerto)"),
    ("Legal", r"(contrato|denuncia|marca|ley|abogado)"),
    ("Banca Online", r"(banco|transferencia|cbu|alias|cuenta|fintech)"),
    ("Automóviles", r"(auto|vehículo|patente|nafta|seguro|itv|verificación)"),
    ("Belleza y Cuidado", r"(skincare|piel|protector|cabello|crema|maquillaje)"),
    ("Hogar / Decoración", r"(cocina|colchón|organización|limpieza|decoración)"),
    ("Gaming", r"(juego|pc gamer|consola|steam|play|xbox)"),
]

TEMPLATES = [
    "Qué es {q} y cómo funciona (guía simple)",
    "Cómo usar {q} paso a paso",
    "Pros y contras de {q} (tabla)",
    "Errores comunes con {q} y cómo evitarlos",
    "Alternativas a {q}: comparativa rápida",
]

def classify(query:str)->str:
    q = query.lower()
    for cat, pat in CATS:
        if re.search(pat, q):
            return cat
    return "General"

def build_topics(queries, limit):
    rows = [["Categoria","Tema"]]
    used = set()
    for q in queries:
        if q.lower() in used: continue
        used.add(q.lower())
        cat = classify(q)
        for t in TEMPLATES[:2]:  # 2 plantillas por query para no desbordar
            rows.append([cat, t.format(q=q)])
            if len(rows) >= limit+1: break
        if len(rows) >= limit+1: break
    return rows

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="topics_auto.csv")
    ap.add_argument("--geo", default="AR")
    ap.add_argument("--limit", type=int, default=80, help="máx. filas (sin incluir encabezado)")
    args = ap.parse_args()

    pytrends = TrendReq(hl='es-419', tz=-180)  # UTC-3
    # Tendencias del momento (daily + realtime fallback)
    df = pytrends.trending_searches(pn='argentina')
    queries = [q for q in df[0].tolist() if isinstance(q, str)]
    if len(queries) < 10:
        # fallback
        kws = ['dólar', 'seguro', 'viajes', 'guitarra', 'bitcoin', 'IA', 'rutina', 'hosting', 'tarjeta']
        pytrends.build_payload(kws, timeframe='now 7-d', geo=args.geo)
        related = pytrends.related_queries()
        for kw, val in (related or {}).items():
            for k in ('top','rising'):
                if val.get(k) is not None:
                    queries += [x for x in val[k]['query'].tolist() if isinstance(x, str)]
        queries = list(dict.fromkeys(queries))  # unique

    rows = build_topics(queries, args.limit)
    with open(args.out, "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(rows)
    print(f"[OK] Generado {args.out} con {len(rows)-1} temas.")

if __name__ == "__main__":
    main()
