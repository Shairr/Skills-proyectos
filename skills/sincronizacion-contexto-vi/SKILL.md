---
name: sincronizacion-contexto-vi
description: >-
  Motor de sincronizacion remota y verificacion de integridad de contexto (Ingesta Unica / Zero-Token Waste)
  para los proyectos V.I (Sistema de Software y Redaccion Cientifica ESPE). Verifica hashes SHA-256 de PDFs,
  Excel PRISMA y metadatos de Google Docs (Requisitos_Sistema_VI y DesarrolloHistoriasUsuario), sincroniza el submodulo
  del Hub de Skills desde GitHub y destila incrementalmente solo archivos nuevos o modificados sin recargar toda la documentacion.
---

# Skill de Sincronización Remota y Destilación Incremental (`sincronizacion-contexto-vi`)

Esta *skill* garantiza que todos los integrantes del equipo (Denilson Celi y Farid/Raúl Hinojoza) trabajen desde sus respectivas instancias locales y remotas de Antigravity bajo **exactamente el mismo contexto, las mismas skills y la misma versión de requisitos, bibliografía y avance del desarrollo**, consumiendo **cero tokens adicionales** cuando los documentos fuente no han cambiado.

---

## 1. Arquitectura de Ingesta Única (Zero-Token Waste)

1. **Prohibición de Lectura Masiva por Sesión:**
   * El agente **NUNCA** debe abrir ni procesar los 21 PDFs, el archivo Excel `T4_Grupo2_Celi_Hinojoza.xlsx`, el documento completo `Requisitos_Sistema_VI` ni `DesarrolloHistoriasUsuario` al iniciar una conversación.
   * El conocimiento ya se encuentra destilado en archivos Markdown indexados dentro del Hub compartido (`.agents/hub/skills/*/references/*.md`).
2. **Registro Criptográfico (`manifest_hashes.json`):**
   * En la raíz del Hub (`.agents/hub/manifest_hashes.json`) se almacena el hash `SHA-256` y tamaño en bytes de cada archivo PDF/Excel/Guía del proyecto de Investigación, así como los identificadores oficiales de Google Docs:
     * `Requisitos_Sistema_VI` (`1Mlkr7-XK4ipoJ9NMW0Hrz_echv9Dq7sx`): Especificación base de requisitos de software (RF, RNF, US, CP).
     * `DesarrolloHistoriasUsuario` (`1FGG-qU8Cs3kwB6vHbQWRF7-2UWxD8YZX2cNB5CwbcPs`): Bitácora técnica del progreso de implementación y fuente de verdad para la metodología del artículo científico.
3. **Sincronización Automática al Iniciar Sesión (`SessionStart` Hook):**
   * Al abrir cualquier conversación nueva en Antigravity, el hook `.agents/hooks.json` ejecuta automáticamente `.agents/hub/scripts/session_start_sync.cmd` (que invoca a `.agents/hub/scripts/sync_context.py --hook`).
   * Este script realiza un `git pull --ff-only origin main` sobre el submódulo `.agents/hub` y verifica en menos de 1.5 segundos si todos los archivos locales coinciden con `manifest_hashes.json`.

---

## 2. Comandos del Script de Sincronización (`sync_context.py`)

Cuando el usuario pida explícitamente **"actualizar las skills"**, **"sincronizar contexto"**, **"incorporar un nuevo PDF/Excel"**, **"actualizar los requisitos desde Google Docs"** o **"sincronizar historias de usuario de desarrollo"**, ejecuta:

```powershell
# 1. Verificar estado del Hub y detectar si hay PDFs/Excel nuevos o cambios en el submódulo
python .agents/hub/scripts/sync_context.py --check

# 2. Sincronizar dinámicamente el contenido de DesarrolloHistoriasUsuario desde Google Docs
python .agents/hub/scripts/sync_context.py --sync-gdocs

# 3. Actualizar el submódulo de skills desde GitHub (https://github.com/Shairr/Skills-proyectos.git)
python .agents/hub/scripts/sync_context.py --pull

# 4. Recalcular y registrar hashes en manifest_hashes.json tras haber destilado un documento nuevo
python .agents/hub/scripts/sync_context.py --update-manifest

# 5. Publicar una actualización de las skills en el Hub remoto para que el compañero la reciba automáticamente
git -C .agents/hub add -A && git -C .agents/hub commit -m "chore(skills): actualizar contexto destilado" && git -C .agents/hub push origin main
```

---

## 3. Protocolo para Incorporar Nuevos Documentos (Solo cuando `--check` reporta cambios)

* **Caso A — Nuevo PDF o actualización del Excel PRISMA en `V.I_Documentacion`:**
  1. Si `sync_context.py --check` lista un archivo como `[NEW]` o `[MODIFIED]`, lee **únicamente ese archivo específico**.
  2. Extrae su ficha técnica (autores, año, arquitectura, dataset, métricas de exactitud/FPS, manejo de ROI y limitaciones) y agrégala a `.agents/hub/skills/redaccion-cientifica-espe/references/corpus_articulos.md`.
  3. Ejecuta `python .agents/hub/scripts/sync_context.py --update-manifest` y haz `git push` del Hub (`.agents/hub`).
* **Caso B — Cambio en Google Docs `Requisitos_Sistema_VI` (`1Mlkr7-XK4ipoJ9NMW0Hrz_echv9Dq7sx`):**
  1. Lee el documento en Google Docs con `gdocs readonly read 1Mlkr7-XK4ipoJ9NMW0Hrz_echv9Dq7sx --comments=false`.
  2. Actualiza las tablas correspondientes en `.agents/hub/skills/desarrollo-sistema-vi/references/arquitectura_y_datos_vi.md` y `requisitos_funcionales_y_no_funcionales.md`.
  3. Haz `git commit` y `git push` en `.agents/hub` para que todos los desarrolladores reciban la nueva especificación al abrir su siguiente sesión.
* **Caso C — Cambio o nuevo avance en Google Docs `DesarrolloHistoriasUsuario` (`1FGG-qU8Cs3kwB6vHbQWRF7-2UWxD8YZX2cNB5CwbcPs`):**
  1. Sincroniza ejecutando `python .agents/hub/scripts/sync_context.py --sync-gdocs`.
  2. Verifica que las nuevas historias (`US-XX`), algoritmos matemáticos (Shoelace, Ray-Casting), bounding box, telemetría y pruebas queden reflejados en `.agents/hub/skills/redaccion-cientifica-espe/references/desarrollo_sistema_historias.md`.
  3. Ejecuta `git commit` y `git push` en `.agents/hub` para que la sección de Desarrollo / Metodología del artículo científico siempre cuente con la última evidencia empírica del sistema.
