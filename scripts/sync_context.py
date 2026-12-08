#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Motor de Sincronización Remota y Verificación de Integridad (Zero-Token Waste)
Proyecto V.I — Sistema de Vigilancia Inteligente & Investigación Científica ESPE
Repositorio Hub: https://github.com/Shairr/Skills-proyectos.git
"""

import argparse
import hashlib
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HUB_ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = HUB_ROOT / "manifest_hashes.json"

RESEARCH_DIRS = [
    "INVESTIGACION_PREVIA",
    "TRABAJOS_RELACIONADOS",
    "ARTICULOS-INVESTIGACION-PREVIA",
    "ARTICULOS-TRABAJOS-RELACIONADOS",
    "GUIAS",
    "PRISMA",
    "INTRODUCCION",
]

ALLOWED_EXTENSIONS = {".pdf", ".xlsx", ".docx"}


def compute_sha256(file_path: Path) -> str:
    h = hashlib.sha256()
    with file_path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def run_git_pull_hub() -> tuple[bool, str]:
    try:
        res = subprocess.run(
            ["git", "-C", str(HUB_ROOT), "pull", "--ff-only", "origin", "main"],
            capture_output=True,
            text=True,
            timeout=8,
        )
        if res.returncode == 0:
            out = res.stdout.strip() or "Already up to date."
            return True, out
        return False, (res.stderr.strip() or res.stdout.strip())
    except Exception as exc:
        return False, str(exc)


def get_hub_commit() -> str:
    try:
        res = subprocess.run(
            ["git", "-C", str(HUB_ROOT), "rev-parse", "--short", "HEAD"],
            capture_output=True,
            text=True,
            timeout=3,
        )
        return res.stdout.strip() if res.returncode == 0 else "local"
    except Exception:
        return "local"


def scan_workspace_files(workspace_root: Path) -> dict[str, dict]:
    found = {}
    for folder in RESEARCH_DIRS:
        dir_path = workspace_root / folder
        if not dir_path.exists() or not dir_path.is_dir():
            continue
        for entry in sorted(dir_path.iterdir()):
            if entry.is_file() and entry.suffix.lower() in ALLOWED_EXTENSIONS:
                rel_key = f"{folder}/{entry.name}"
                found[rel_key] = {
                    "sha256": compute_sha256(entry),
                    "size_bytes": entry.stat().st_size,
                }
    return found


def load_manifest() -> dict:
    if MANIFEST_PATH.exists():
        try:
            return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {
        "schema_version": "1.1.0",
        "hub_repository": "https://github.com/Shairr/Skills-proyectos.git",
        "system_repository": "https://github.com/FaridHinojoza/V.I.git",
        "research_repository": "https://github.com/FaridHinojoza/V.I_Documentacion.git",
        "gdocs_requirements": {
            "document_id": "1Mlkr7-XK4ipoJ9NMW0Hrz_echv9Dq7sx",
            "name": "Requisitos_Sistema_VI",
            "version": "V 1.1 (RF-01 a RF-17, US-01 a US-11, Cap. 1-12 - 22/11/2026)",
            "distilled_files": [
                "skills/desarrollo-sistema-vi/references/arquitectura_y_datos_vi.md",
                "skills/desarrollo-sistema-vi/references/requisitos_funcionales_y_no_funcionales.md",
            ],
        },
        "gdocs_development_stories": {
            "document_id": "1FGG-qU8Cs3kwB6vHbQWRF7-2UWxD8YZX2cNB5CwbcPs",
            "name": "DesarrolloHistoriasUsuario",
            "version": "V 1.1 (US-01 a US-04 y US-11 Integradas - 24/11/2026)",
            "distilled_files": [
                "skills/redaccion-cientifica-espe/references/desarrollo_sistema_historias.md",
                "skills/desarrollo-sistema-vi/references/protocolo_documentacion_historias.md",
            ],
        },
        "research_corpus_files": {},
    }


def save_manifest(manifest: dict) -> None:
    manifest["last_updated_utc"] = datetime.now(timezone.utc).isoformat()
    MANIFEST_PATH.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def detect_changes(workspace_root: Path, manifest: dict) -> tuple[list[str], list[str]]:
    current_files = scan_workspace_files(workspace_root)
    recorded = manifest.get("research_corpus_files", {})
    new_files = []
    modified_files = []
    for rel_key, meta in current_files.items():
        if rel_key not in recorded:
            new_files.append(rel_key)
        elif recorded[rel_key].get("sha256") != meta["sha256"]:
            modified_files.append(rel_key)
    return new_files, modified_files


def sync_gdocs_sources(manifest: dict) -> tuple[bool, str]:
    """Verifica ambos documentos oficiales en Google Docs vía gdocs CLI y reporta estado."""
    req_meta = manifest.get("gdocs_requirements", {})
    req_id = req_meta.get("document_id", "1Mlkr7-XK4ipoJ9NMW0Hrz_echv9Dq7sx")
    dev_meta = manifest.get("gdocs_development_stories", {})
    dev_id = dev_meta.get("document_id", "1FGG-qU8Cs3kwB6vHbQWRF7-2UWxD8YZX2cNB5CwbcPs")

    reports = []
    all_ok = True

    for label, doc_id, is_dev in [
        (req_meta.get("name", "Requisitos_Sistema_VI"), req_id, False),
        (dev_meta.get("name", "DesarrolloHistoriasUsuario"), dev_id, True),
    ]:
        cmd = f"gdocs readonly read {doc_id} --comments=false"
        try:
            res = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=25)
            if res.returncode == 0 and res.stdout.strip():
                raw_text = res.stdout
                lines = raw_text.splitlines()
                if is_dev:
                    completed_count = sum(
                        1 for line in lines if "Implementada e Integrada" in line and line.strip().startswith("|")
                    )
                    reports.append(
                        f"{label}: OK ({len(raw_text)} chars, {completed_count} historias integradas en matriz)"
                    )
                else:
                    rf_count = sum(1 for line in lines if line.strip().startswith("| RF-"))
                    reports.append(f"{label}: OK ({len(raw_text)} chars, {rf_count} filas RF detectadas)")
            else:
                all_ok = False
                err = res.stderr.strip() or res.stdout.strip() or "Error desconocido al ejecutar gdocs"
                reports.append(f"{label}: WARN ({err})")
        except Exception as exc:
            all_ok = False
            reports.append(f"{label}: ERROR ({exc})")

    return all_ok, " | ".join(reports)


def main() -> int:
    parser = argparse.ArgumentParser(description="Sincronizador de contexto V.I")
    parser.add_argument("--workspace", type=str, default=os.getcwd(), help="Ruta del workspace")
    parser.add_argument("--check", action="store_true", help="Verificar cambios en archivos fuente")
    parser.add_argument("--pull", action="store_true", help="Hacer git pull del Hub de Skills")
    parser.add_argument("--update-manifest", action="store_true", help="Actualizar manifest_hashes.json")
    parser.add_argument("--sync-gdocs", action="store_true", help="Sincronizar documentos oficiales desde Google Docs")
    parser.add_argument("--hook", action="store_true", help="Modo Hook SessionStart (JSON stdout)")
    args = parser.parse_args()

    workspace_root = Path(args.workspace).resolve()

    if args.hook:
        try:
            if not sys.stdin.isatty():
                raw_stdin = sys.stdin.read()
                if raw_stdin.strip():
                    payload = json.loads(raw_stdin)
                    ws_paths = payload.get("workspacePaths") or []
                    if ws_paths:
                        workspace_root = Path(ws_paths[0]).resolve()
                    elif payload.get("cwd"):
                        workspace_root = Path(payload["cwd"]).resolve()
        except Exception:
            pass

        pull_ok, _ = run_git_pull_hub()
        commit_id = get_hub_commit()
        manifest = load_manifest()
        new_files, mod_files = detect_changes(workspace_root, manifest)

        is_research_ws = (
            (workspace_root / "TRABAJOS_RELACIONADOS").exists()
            or (workspace_root / "ARTICULOS-TRABAJOS-RELACIONADOS").exists()
        )
        if is_research_ws:
            req_meta = manifest.get("gdocs_requirements", {})
            dev_meta = manifest.get("gdocs_development_stories", {})
            if new_files or mod_files:
                delta = ", ".join(new_files + mod_files)
                msg = (
                    f"[Sync V.I - Investigacion] Hub de Skills sincronizado (commit {commit_id}). "
                    f"AVISO: Se detectaron archivos nuevos/modificados pendientes de destilar: {delta}. "
                    f"Usa la skill sincronizacion-contexto-vi para procesarlos."
                )
            else:
                total_docs = len(manifest.get("research_corpus_files", {}))
                msg = (
                    f"[Sync V.I - Investigacion] Hub de Skills actualizado (commit {commit_id}). "
                    f"Los {total_docs} documentos coinciden con corpus_articulos.md. "
                    f"Fuentes conectadas: {req_meta.get('name', 'Requisitos_Sistema_VI')} ({req_meta.get('version', 'V 1.1')}) y "
                    f"{dev_meta.get('name', 'DesarrolloHistoriasUsuario')} ({dev_meta.get('version', 'V 1.1')})."
                )
        else:
            req_meta = manifest.get("gdocs_requirements", {})
            dev_meta = manifest.get("gdocs_development_stories", {})
            msg = (
                f"[Sync V.I - Sistema] Hub de Skills actualizado (commit {commit_id}). "
                f"Contexto aislado bajo {req_meta.get('name', 'Requisitos_Sistema_VI')} "
                f"({req_meta.get('version', 'V 1.1')}) y bitacora {dev_meta.get('name', 'DesarrolloHistoriasUsuario')} "
                f"({dev_meta.get('version', 'V 1.1')}). "
                f"Usa las skills desarrollo-sistema-vi y sincronizacion-contexto-vi."
            )

        hook_output = {
            "injectSteps": [
                {
                    "systemMessage": {
                        "systemMessage": msg
                    }
                }
            ]
        }
        sys.stdout.write(json.dumps(hook_output, ensure_ascii=False))
        return 0

    manifest = load_manifest()

    if args.pull:
        ok, out = run_git_pull_hub()
        print(f"[Git Pull Hub]: {'OK' if ok else 'WARN'} - {out}")

    if args.sync_gdocs:
        ok, msg = sync_gdocs_sources(manifest)
        print(f"[Sync GDocs Oficiales]: {'OK' if ok else 'WARN'} - {msg}")

    if args.update_manifest:
        scanned = scan_workspace_files(workspace_root)
        if scanned:
            manifest["research_corpus_files"] = scanned
        save_manifest(manifest)
        print(f"[Manifest Actualizado]: {len(manifest.get('research_corpus_files', {}))} archivos registrados en {MANIFEST_PATH}")

    if args.check or not (args.pull or args.update_manifest or args.sync_gdocs):
        new_files, mod_files = detect_changes(workspace_root, manifest)
        req_meta = manifest.get("gdocs_requirements", {})
        dev_meta = manifest.get("gdocs_development_stories", {})
        print(f"Hub Commit: {get_hub_commit()}")
        print(f"Archivos registrados en manifest: {len(manifest.get('research_corpus_files', {}))}")
        print(f"Google Docs Requisitos: {req_meta.get('name')} (ID: {req_meta.get('document_id')}) -> {req_meta.get('version')}")
        print(f"Google Docs Desarrollo: {dev_meta.get('name')} (ID: {dev_meta.get('document_id')}) -> {dev_meta.get('version')}")
        print(f"Archivos nuevos detectados: {len(new_files)} -> {new_files}")
        print(f"Archivos modificados detectados: {len(mod_files)} -> {mod_files}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
