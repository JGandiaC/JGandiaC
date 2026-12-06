<!-- ═══════════════════════════════  HERO  ═══════════════════════════════ -->
<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg">
    <img alt="Javier Gandía — IA · DevOps · Ciberseguridad · Auditoría interna" src="./assets/hero-dark.svg" width="100%">
  </picture>
</div>

<!-- ═════════════════════════════  SOBRE MÍ  ═════════════════════════════ -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-about-dark.svg">
  <img alt="Sobre mí" src="./assets/section-about-light.svg" width="100%">
</picture>

<table>
<tr>
<td width="56%" valign="top">

Soy **Javier**. Trabajo donde se cruzan la **auditoría interna**, la **ciberseguridad** y la **IA aplicada**: construyo las plataformas que permiten auditar más, mejor y con evidencia.

Diseño **sistemas de IA en producción** (RAG, agentes, MCP, voz), los despliego con prácticas **DevOps** sobre **Docker y Kubernetes** y los protejo con **seguridad por defecto**: OAuth2, RBAC, cifrado y hardening. Para construirlos uso todo el stack — **Next.js**, **FastAPI**, Go — y llego hasta mobile y sistemas cuando hace falta.

> La mayoría de mis proyectos son **privados**. Aquí verás el *qué* y el *cómo*; las métricas de abajo incluyen ese trabajo de forma agregada.

</td>
<td width="44%" valign="top">

```ts
const javier = {
  ai:       ["RAG", "LLMs", "multiagente", "MCP"],
  devops:   ["Docker", "Kubernetes", "Helm", "CI/CD"],
  security: ["hardening", "OAuth2/RBAC", "cifrado"],
  audit:    ["control interno", "riesgos", "evidencia"],
  build:    "Next.js · FastAPI · Go",
};
```

</td>
</tr>
</table>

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

<div align="center">

<img src="https://skillicons.dev/icons?i=nextjs,react,ts,tailwind,vue,astro,threejs,nodejs,express,python,fastapi,flask&perline=12" alt="frontend y backend">
<br><br>
<img src="https://skillicons.dev/icons?i=go,swift,kotlin,rust,c,bash,perl,powershell,postgres,redis,mongodb,azure&perline=12" alt="lenguajes y datos">
<br><br>
<img src="https://skillicons.dev/icons?i=docker,kubernetes,prometheus,githubactions,nginx,linux,debian,vitest,jest,selenium,git&perline=12" alt="infraestructura y calidad">

</div>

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
<a href="https://github.com/JGandiaC"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"></a>

</div>

<!-- ═════════════════════════════  FOOTER  ═══════════════════════════════ -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg">
  <img alt="" src="./assets/footer-light.svg" width="100%">
</picture>
