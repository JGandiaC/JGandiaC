<!-- ═══════════════════════════════  HERO  ═══════════════════════════════ -->
<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg">
    <img alt="Javi Gandía — IA · DevOps · Ciberseguridad · Auditoría interna" src="./assets/hero-dark.svg" width="100%">
  </picture>
  <p><a href="https://jgandiac.github.io"><b>Ver el portfolio completo con el mapa interactivo de la plataforma</b></a></p>
</div>

<!-- ═════════════════════════════  SOBRE MÍ  ═════════════════════════════ -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-about-dark.svg">
  <img alt="Sobre mí" src="./assets/section-about-light.svg" width="100%">
</picture>

Soy **Javi**. Trabajo en el área de **auditoría interna** de un gran grupo empresarial, donde diseño, desarrollo y opero buena parte de su plataforma tecnológica: desde la IA que analiza hallazgos y redacta informes hasta el clúster de Kubernetes en el que corre todo.

Mi perfil está a medio camino entre el auditor y el desarrollador. Entiendo qué necesita una auditoría —evidencia, trazabilidad, control y riesgo— y lo convierto en software que se usa a diario: APIs, aplicaciones web, agentes de IA, automatizaciones y la infraestructura segura que los sostiene. Me ocupo del ciclo completo: análisis, arquitectura, desarrollo, despliegue, seguridad y operación.

**En qué he trabajado**

- **IA corporativa** — middleware multiproveedor (Azure OpenAI, Anthropic, Gemini, Copilot y modelos locales vía Ollama o vLLM) con RAG de citas verificadas, guardrails, caché semántica, control de costes, trazabilidad y voz en tiempo real.
- **Agentes de IA para auditoría** — un equipo de 23 agentes para control interno, riesgos, finanzas y operaciones sobre 80 sociedades; un gateway MCP que da a los asistentes acceso a los datos con los permisos de cada usuario; y un validador que contrasta hallazgos con guías de bastionado para descartar falsos positivos.
- **Redacción asistida** — borradores de informes de auditoría con IA: de la excepción observada a la deficiencia de control con soporte normativo, rating, causa raíz y recomendación, manejable por voz en español, inglés y portugués.
- **Auditoría técnica continua** — agentes que ejecutan la auditoría en servidores UNIX (AIX, HP-UX, Solaris, Linux), Windows, equipos de red (Cisco, Huawei, Juniper), Oracle y SQL Server, con chroot SSH por host y evidencias cifradas de extremo a extremo; nodos locales que convierten cada incumplimiento en un hallazgo con ciclo de vida y SLA, y una consola global de cumplimiento y riesgo residual.
- **Aplicaciones del área** — portal de acceso único con SSO (Office 365 y LDAP) y administración de roles y permisos; gestión de riesgos y planes de acción; plataforma de evidencias; API de correo con plantillas versionadas, colas y reintentos; generación de borradores en Word; gestión documental y de tipos de cambio.
- **Plataforma y DevOps** — Kubernetes (AKS) con Helm, KEDA y Kustomize; Kong como API gateway con OAuth2 y un plugin propio en Lua para RBAC; túnel SSH que publica LLMs locales dentro del clúster sin exponerlos; Airflow para procesos batch con alertas por correo y Teams; métricas en Prometheus y pruebas de carga con k6.
- **Proyectos propios** — sistema de gestión para un centro médico (agenda, pacientes, facturación Veri\*factu, recordatorios por WhatsApp y consentimientos firmados en tablet) desplegado on-premise en Debian y Docker con acceso por VPN WireGuard; y su web corporativa en Astro con CSP estricta.

> La mayor parte de este trabajo vive en repositorios **privados**. Aquí cuento el *qué* y el *cómo*; las métricas de más abajo lo incluyen de forma agregada.

<!-- ═════════════════════════════  QUÉ HAGO  ═════════════════════════════ -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-focus-dark.svg">
  <img alt="Qué hago" src="./assets/section-focus-light.svg" width="100%">
</picture>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/focus-dark.svg">
    <img alt="Áreas de trabajo" src="./assets/focus-light.svg" width="100%">
  </picture>
</div>

<!-- ═════════════════════════════  LO QUE CONSTRUYO  ═════════════════════ -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-work-dark.svg">
  <img alt="Lo que construyo" src="./assets/section-work-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/flow-nexia-dark.svg">
  <img alt="Flujo de NexIA" src="./assets/flow-nexia-light.svg" width="100%">
</picture>

**NexIA** — middleware de IA corporativo en **FastAPI**: un único contrato HTTP por encima de proveedores de IA y almacenes vectoriales intercambiables. Routing con failover, guardrails, caché semántica, control de costes, trazabilidad, RAG evaluado con métricas y voz en tiempo real. Desplegado en **Kubernetes**.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/flow-audit-dark.svg">
  <img alt="Flujo de auditoría continua" src="./assets/flow-audit-light.svg" width="100%">
</picture>

**Auditoría continua asistida por IA** — agentes en **Go** que recogen evidencias cifradas, consola central de cumplimiento y un validador que contrasta hallazgos con guías de bastionado mediante **RAG + LLM** para reducir falsos positivos. Completado con un gateway **MCP** y frontales en **Next.js**.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/flow-agents-dark.svg">
  <img alt="Flujo del sistema multiagente de auditoría interna" src="./assets/flow-agents-light.svg" width="100%">
</picture>

**Sistema multiagente para auditoría interna** — 23 agentes especializados en control interno, riesgos, finanzas y operaciones sobre un grupo de 80 sociedades. Un orquestador decide qué especialistas intervienen y los ejecuta en paralelo. Reglas innegociables: **nada inventado**, las cifras salen de código verificable y cada hallazgo cita su evidencia.

<!-- ═════════════════════════════  SEGURIDAD & AUDITORÍA  ════════════════ -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-sec-dark.svg">
  <img alt="Seguridad & Auditoría" src="./assets/section-sec-light.svg" width="100%">
</picture>

<table>
<tr>
<td width="50%" valign="top">

**Ciberseguridad e infraestructura IT**

- Bastionado y hardening de dispositivos IT y de red
- Cifrado de evidencias de extremo a extremo (Curve25519 + XSalsa20-Poly1305)
- API gateway con OAuth2 y **plugin propio de Kong** para RBAC
- Acceso corporativo con LDAP, JWT y mínimo privilegio
- Redes privadas: VPN WireGuard y túneles SSH salientes
- Auditoría de contraseñas y gestión de secretos en Kubernetes
- Guardrails y moderación en sistemas de IA

</td>
<td width="50%" valign="top">

**Auditoría interna y control**

- Auditoría continua frente a guías oficiales de bastionado
- Cumplimiento por tecnología e indicador, controles y riesgo residual
- Control interno y riesgos sobre grupos multisociedad
- Evidencia trazable y verificable en cada hallazgo
- Reducción de falsos positivos con RAG + LLM
- Informes automatizados (Excel, PDF) con trazabilidad completa
- Observabilidad: métricas, trazas y costes de cada llamada a IA

</td>
</tr>
</table>

<!-- ═════════════════════════════  TECH STACK  ═══════════════════════════ -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-stack-dark.svg">
  <img alt="Tech Stack" src="./assets/section-stack-light.svg" width="100%">
</picture>

<table>
<tr><td width="22%"><b>IA y agentes</b></td><td>
Azure OpenAI · Anthropic · Google Gemini · Microsoft Copilot · Ollama · vLLM · LM Studio<br>
RAG · embeddings · caché semántica · evaluación de recuperación · MCP · sistemas multiagente<br>
Voz: ElevenLabs · Azure Speech · STT / TTS · sesiones realtime (WebRTC)
</td></tr>
<tr><td><b>Frontend</b></td><td>
<img src="https://skillicons.dev/icons?i=nextjs,react,ts,tailwind,vue,astro,threejs&perline=12" alt="nextjs,react,ts,tailwind,vue,astro,threejs" height="44"><br>
shadcn/ui · Radix · Zustand · Pinia · PrimeVue · Recharts · Motion · next-intl · Vite
</td></tr>
<tr><td><b>Backend y APIs</b></td><td>
<img src="https://skillicons.dev/icons?i=python,fastapi,flask,nodejs,express,go&perline=12" alt="python,fastapi,flask,nodejs,express,go" height="44"><br>
Pydantic · SQLAlchemy · Alembic · Mongoose · OpenAPI / Swagger · colas con Redis · python-docx
</td></tr>
<tr><td><b>Datos</b></td><td>
<img src="https://skillicons.dev/icons?i=postgres,redis,mongodb&perline=12" alt="postgres,redis,mongodb" height="44"><br>
SQL Server · Oracle · pgvector · Redis Stack · ChromaDB · GridFS · Airflow · Pandas · NumPy
</td></tr>
<tr><td><b>DevOps y cloud</b></td><td>
<img src="https://skillicons.dev/icons?i=docker,kubernetes,azure,githubactions,prometheus&perline=12" alt="docker,kubernetes,azure,githubactions,prometheus" height="44"><br>
AKS · Helm · KEDA · Kustomize · Kong · Open Policy Agent · Nginx · k6
</td></tr>
<tr><td><b>Seguridad</b></td><td>
OAuth2 · SSO con Office 365 · LDAP · JWT · RBAC con plugin propio de Kong (Lua)<br>
Cifrado Curve25519 / XSalsa20-Poly1305 y RSA + AES · chroot SSH · túneles SSH · VPN WireGuard · CSP estricta<br>
Bastionado de UNIX, Windows, equipos de red y bases de datos · auditoría de contraseñas
</td></tr>
<tr><td><b>Sistemas y scripting</b></td><td>
<img src="https://skillicons.dev/icons?i=linux,bash,powershell,perl,c,rust&perline=12" alt="linux,bash,powershell,perl,c,rust" height="44"><br>
Debian · AIX · HP-UX · Solaris · Windows Server · Cisco · Huawei · Juniper · Lua
</td></tr>
<tr><td><b>Mobile</b></td><td>
<img src="https://skillicons.dev/icons?i=swift,kotlin&perline=12" alt="swift,kotlin" height="44">
</td></tr>
<tr><td><b>Calidad</b></td><td>
<img src="https://skillicons.dev/icons?i=vitest,jest,selenium,git&perline=12" alt="vitest,jest,selenium,git" height="44"><br>
Pytest · Playwright · Ruff · ESLint · Prettier
</td></tr>
</table>

<!-- ═════════════════════════════  ACTIVIDAD  ════════════════════════════ -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-stats-dark.svg">
  <img alt="Actividad" src="./assets/section-stats-light.svg" width="100%">
</picture>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/stats-dark.svg">
    <img alt="Estadísticas de GitHub" src="./assets/stats-light.svg" width="100%">
  </picture>
  <br><br>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/languages-dark.svg">
    <img alt="Lenguajes más usados" src="./assets/languages-light.svg" width="100%">
  </picture>
  <br><br>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/calendar-dark.svg">
    <img alt="Calendario de actividad" src="./assets/calendar-light.svg" width="100%">
  </picture>
  <br>
  <sub>Estadísticas agregadas (públicas + privadas) · se regeneran cada día</sub>
</div>

<!-- ═════════════════════════════  RITMO  ════════════════════════════════ -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-rhythm-dark.svg">
  <img alt="Ritmo de trabajo" src="./assets/section-rhythm-light.svg" width="100%">
</picture>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/punchcard-dark.svg">
    <img alt="Cuándo programo: commits por día y hora" src="./assets/punchcard-light.svg" width="100%">
  </picture>
</div>

<!-- ═════════════════════════════  AHORA MISMO  ══════════════════════════ -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-now-dark.svg">
  <img alt="Ahora mismo" src="./assets/section-now-light.svg" width="100%">
</picture>

- Llevando **IA multiagente** a la auditoría interna, con evidencia verificable
- Evolucionando **NexIA**: RAG medible, guardrails, costes y voz en tiempo real
- Operando servicios en **Kubernetes** con Kong, Helm y autoescalado con KEDA
- Reforzando la **seguridad** de toda la plataforma: RBAC, cifrado y hardening
- Construyendo frontales en **Next.js** para herramientas de auditoría

<details>
<summary><b>Cómo trabajo</b></summary>
<br>

| Principio | En la práctica |
|---|---|
| **Mentalidad de auditor** | Evidencia y trazabilidad en todo lo que construyo |
| **Calidad sostenible** | Tests, tipado estricto y CI desde el día uno |
| **IA con control** | Guardrails, costes y evaluación medible |
| **Seguridad y trazabilidad** | OAuth2, cifrado y evidencia de cada paso |
| **Automatizar lo repetible** | Scripts, pipelines y despliegues reproducibles |

</details>

<!-- ═════════════════════════════  CONTACTO  ═════════════════════════════ -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-contact-dark.svg">
  <img alt="Conecta" src="./assets/section-contact-light.svg" width="100%">
</picture>

<div align="center">

<!-- Añade tus enlaces descomentando y sustituyendo TODO:
<a href="https://www.linkedin.com/in/TODO"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
<a href="mailto:TODO@example.com"><img src="https://img.shields.io/badge/Email-ff2e88?style=for-the-badge&logo=maildotru&logoColor=white" alt="Email"></a>
-->
<a href="https://jgandiac.github.io"><img src="https://img.shields.io/badge/Portfolio-jgandiac.github.io-a855f7?style=for-the-badge" alt="Portfolio"></a>
<a href="https://github.com/JGandiaC"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"></a>

</div>

<!-- ═════════════════════════════  FOOTER  ═══════════════════════════════ -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg">
  <img alt="" src="./assets/footer-light.svg" width="100%">
</picture>
