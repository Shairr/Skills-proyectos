---
name: sincronizacion-contexto-vi
description: >-
  Motor de sincronizacion remota y verificacion de integridad de contexto (Ingesta Unica / Zero-Token Waste)
  para los proyectos V.I (Sistema de Software y Redaccion Cientifica ESPE). Verifica hashes SHA-256 de los 28
  documentos locales (PDFs, Excel PRISMA y guias), sincroniza metadatos y avances desde Google Docs
  (Requisitos_Sistema_VI V 1.2 y DesarrolloHistoriasUsuario), actualiza el submodulo del Hub de Skills desde GitHub
  y destila incrementalmente solo archivos o secciones nuevas sin recargar toda la documentacion.
---

# Skill de Sincronización Remota y Destilación Incremental (`sincronizacion-contexto-vi`)

Esta *skill* garantiza que todos los integrantes del equipo (Denilson Celi y Farid/Raúl Hinojoza) trabajen desde sus respectivas instancias locales y remotas de Antigravity bajo **exactamente el mismo contexto, las mismas skills y la misma versión de requisitos, bibliografía y avance del desarrollo**, consumiendo **cero tokens adicionales** cuando los documentos fuente no han cambiado.

---

## 1. Arquitectura de Ingesta Única (Zero-Token Waste)

1. **Prohibición de Lectura Masiva por Sesión:**
   * El agente **NUNCA** debe abrir ni procesar los 21 PDFs científicos, el archivo Excel `T4_Grupo2_Celi_Hinojoza.xlsx`, el documento completo `Requisitos_Sistema_VI` ni `DesarrolloHistoriasUsuario` al iniciar una conversación normal.
   * El conocimiento ya se encuentra destilado en archivos Markdown indexados dentro del Hub compartido (`.agents/hub/skills/*/references/*.md`).
2. **Registro Criptográfico (`manifest_hashes.json`):**
   * En la raíz del Hub (`.agents/hub/manifest_hashes.json`) se almacena el hash `SHA-256` y tamaño en bytes de los 28 archivos locales del proyecto de Investigación (21 artículos PDF, guías, Excel PRISMA y borradores base), así como los identificadores y versiones oficiales de Google Docs:
     * `Requisitos_Sistema_VI` (`1Mlkr7-XK4ipoJ9NMW0Hrz_echv9Dq7sx`): Especificación oficial V 1.2 (Capítulos 1 al 12, `RF-01` a `RF-17`, `RNF-01` a `RNF-08`, `US-01` a `US-11`, `CP-01` a `CP-09`, 8 métricas computacionales + 4 de efectividad en `.json`, YOLOv11 + ByteTrack y MongoDB local en Docker Compose).
     * `DesarrolloHistoriasUsuario` (`1FGG-qU8Cs3kwB6vHbQWRF7-2UWxD8YZX2cNB5CwbcPs`): Bitácora técnica continua del progreso de implementación (`US-01` a `US-09`, `US-11` y `EXT-01` implementadas — 10 de 11 historias completadas; siguiente en cola: `US-10`) y fuente de verdad para la metodología del artículo científico.
3. **Sincronización Automática al Iniciar Sesión (`SessionStart` Hook):**
   * Al abrir cualquier conversación nueva en Antigravity, el hook `.agents/hooks.json` ejecuta automáticamente `.agents/hub/scripts/session_start_sync.cmd` (que invoca a `.agents/hub/scripts/sync_context.py --hook`).
   * Este script realiza un `git pull --ff-only origin main` sobre el submódulo `.agents/hub` y verifica en menos de 1.5 segundos si todos los archivos locales coinciden con `manifest_hashes.json`.

---

## 2. Comandos del Script de Sincronización (`sync_context.py`)

Cuando el usuario pida explícitamente **"actualizar las skills"**, **"sincronizar contexto"**, **"incorporar un nuevo PDF/Excel"**, **"actualizar los requisitos desde Google Docs"** o **"sincronizar historias de usuario de desarrollo"**, inicializa primero `gdocs` si vas a leer Google Docs (`& "C:\Users\Usuario\.gemini\config\plugins\gdocs\skills\gdocs\scripts\gdocs.cmd" --version`) y ejecuta:

```powershell
# 1. Actualizar el submódulo de skills desde GitHub (https://github.com/Shairr/Skills-proyectos.git)
python .agents/hub/scripts/sync_context.py --pull

# 2. Verificar estado del Hub y detectar si hay PDFs/Excel nuevos o modificados en el workspace
python .agents/hub/scripts/sync_context.py --check

# 3. Verificar dinámicamente Requisitos_Sistema_VI y DesarrolloHistoriasUsuario desde Google Docs
python .agents/hub/scripts/sync_context.py --sync-gdocs

# 4. Recalcular y registrar hashes en manifest_hashes.json tras haber destilado cambios
python .agents/hub/scripts/sync_context.py --update-manifest

# 5. Publicar una actualización de las skills en el Hub remoto para que el equipo la reciba automáticamente
git -C .agents/hub add -A && git -C .agents/hub commit -m "chore(skills): actualizar contexto destilado" && git -C .agents/hub push origin main
```

---

## 3. Protocolo para Incorporar Nuevos Documentos o Avances

* **Caso A — Nuevo PDF o actualización del Excel PRISMA en `V.I_Documentacion`:**
  1. Si `sync_context.py --check` lista un archivo como nuevo o modificado, lee **únicamente ese archivo específico**.
  2. Extrae su ficha técnica (autores, año, arquitectura, dataset, métricas de exactitud/FPS, manejo de ROI y limitaciones) y agrégala a `.agents/hub/skills/redaccion-cientifica-espe/references/corpus_articulos.md`.
  3. Ejecuta `python .agents/hub/scripts/sync_context.py --update-manifest` y haz `git push` del Hub (`.agents/hub`).
* **Caso B — Cambio en Google Docs `Requisitos_Sistema_VI` (`1Mlkr7-XK4ipoJ9NMW0Hrz_echv9Dq7sx`):**
  1. Lee el documento en Google Docs con `gdocs readonly read 1Mlkr7-XK4ipoJ9NMW0Hrz_echv9Dq7sx --comments=false`.
  2. Actualiza las tablas y secciones correspondientes en `.agents/hub/skills/desarrollo-sistema-vi/SKILL.md`, `references/arquitectura_y_datos_vi.md`, `references/requisitos_funcionales_y_no_funcionales.md` y la versión en `manifest_hashes.json`.
  3. Haz `git commit` y `git push` en `.agents/hub` para que todos los desarrolladores e investigadores reciban la nueva especificación.
* **Caso C — Cambio o nuevo avance en Google Docs `DesarrolloHistoriasUsuario` (`1FGG-qU8Cs3kwB6vHbQWRF7-2UWxD8YZX2cNB5CwbcPs`) o repositorio `V.I`:**
  1. Inspecciona el documento con `gdocs readonly read 1FGG-qU8Cs3kwB6vHbQWRF7-2UWxD8YZX2cNB5CwbcPs --comments=false` y verifica `python .agents/hub/scripts/sync_context.py --sync-gdocs`.
  2. Refleja las nuevas historias integradas (`US-XX`), formulaciones matemáticas (Shoelace, Ray-Casting, padding asimétrico, `imgsz` dinámico), telemetría y pruebas en `.agents/hub/skills/redaccion-cientifica-espe/references/desarrollo_sistema_historias.md` y actualiza la versión en `manifest_hashes.json`.
  3. Ejecuta `git commit` y `git push` en `.agents/hub` y sincroniza los submódulos locales para que ambos repositorios (`V.I` y `V.I_Documentacion`) operen bajo el mismo commit del Hub.
