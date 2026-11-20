# Skills-proyectos — Hub Central de Skills y Contexto Destilado (Proyecto V.I)

Repositorio centralizado de **Skills**, **Referencias Destiladas en Markdown** y **Sincronización Criptográfica (`manifest_hashes.json`)** para que todos los integrantes del equipo (**Denilson Celi** y **Farid / Raúl Hinojoza**) trabajen desde sus respectivas instancias locales y remotas de **Google Antigravity** con **cero sesgo de contexto** y **óptimo consumo de tokens**.

---

## 1. Topología de los 3 Repositorios del Proyecto

| Repositorio | Rol en la Arquitectura | Skills que Consume (`.agents/skills.json`) |
| :--- | :--- | :--- |
| **[`FaridHinojoza/V.I`](https://github.com/FaridHinojoza/V.I.git)** | **Proyecto 1 (Desarrollo del Sistema Web V.I):** Código fuente Python/FastAPI, YOLO, ByteTrack, MongoDB Atlas y HTML5 Canvas. | `desarrollo-sistema-vi`<br>`sincronizacion-contexto-vi` |
| **[`FaridHinojoza/V.I_Documentacion`](https://github.com/FaridHinojoza/V.I_Documentacion.git)** | **Proyecto 2 (Investigación Científica ESPE):** Manuscrito LaTeX (LNCS), diagramas PRISMA/Arquitectura, 21 PDFs, Excel PRISMA y guías docentes. | `redaccion-cientifica-espe`<br>`sincronizacion-contexto-vi` |
| **[`Shairr/Skills-proyectos`](https://github.com/Shairr/Skills-proyectos.git)** | **Repositorio 3 (Este Hub Central):** Submódulo montado en `.agents/hub` dentro de ambos proyectos. | Provee las 3 skills y sus archivos `references/*.md` destilados. |

---

## 2. Estructura del Hub

```text
Skills-proyectos/
├── manifest_hashes.json                           # Hashes SHA-256 de los 21 PDFs, Excel PRISMA y ID de Google Docs
├── scripts/
│   ├── sync_context.py                            # Motor de sincronización automática y verificación SHA-256
│   ├── session_start_sync.cmd                     # Handler de SessionStart para Windows
│   └── session_start_sync.sh                      # Handler de SessionStart para Linux/macOS
└── skills/
    ├── desarrollo-sistema-vi/                     # Skill exclusiva para el Proyecto 1 (Sistema V.I)
    │   ├── SKILL.md
    │   └── references/
    │       ├── arquitectura_y_datos_vi.md
    │       └── requisitos_funcionales_y_no_funcionales.md
    ├── redaccion-cientifica-espe/                 # Skill exclusiva para el Proyecto 2 (Investigación ESPE)
    │   ├── SKILL.md
    │   └── references/
    │       ├── corpus_articulos.md                # Destilación completa de los artículos y métricas PRISMA
    │       ├── guia_redaccion_espe.md             # Normativa metodológica IMRyD ESPE
    │       └── matriz_correcciones.md             # Matriz de correcciones docentes (G.1 a R.7)
    └── sincronizacion-contexto-vi/                # Skill compartida de ingesta única y actualización
        └── SKILL.md
```

---

## 3. Cómo Clonar y Trabajar desde Cualquier Computadora (Guía para el Equipo)

### Opción A: Clonar un proyecto por primera vez (con el Hub de Skills incluido)

```bash
# Para clonar el proyecto de Desarrollo del Sistema V.I:
git clone --recurse-submodules https://github.com/FaridHinojoza/V.I.git

# Para clonar el proyecto de Redacción Científica ESPE:
git clone --recurse-submodules https://github.com/FaridHinojoza/V.I_Documentacion.git
```

### Opción B: Si ya tenías clonado el repositorio sin el submódulo

```bash
git pull origin main
git submodule update --init --recursive
```

### Sincronización Automática en Cada Sesión
Ambos proyectos incluyen `.agents/hooks.json` configurado con el evento `SessionStart`. Cada vez que abras una nueva conversación en Antigravity:
1. El hook hace `git pull` automático de este Hub (`Skills-proyectos`).
2. Verifica en `< 1.5 s` los hashes SHA-256 en `manifest_hashes.json`.
3. Inyecta el estado de sincronización al agente sin releer los 21 PDFs ni el documento completo de requisitos.
