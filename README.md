<!-- ═══════════════════════════════  HERO  ═══════════════════════════════ -->
<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg">
    <img alt="Javier Gandía — Auditor IT · AI Builder · Next.js" src="./assets/hero-dark.svg" width="100%">
  </picture>

  <p>
    <img src="https://komarev.com/ghpvc/?username=JGandiaC&label=visitas&color=00e5ff&style=flat-square" alt="visitas">
    <img src="https://img.shields.io/badge/IA-RAG_·_LLMs_·_MCP-a855f7?style=flat-square" alt="IA">
    <img src="https://img.shields.io/badge/Next.js-16-000000?style=flat-square&logo=nextdotjs" alt="Next.js">
    <img src="https://img.shields.io/badge/FastAPI-async-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI">
    <img src="https://img.shields.io/badge/Kubernetes-AKS-326ce5?style=flat-square&logo=kubernetes&logoColor=white" alt="Kubernetes">
  </p>
</div>

<!-- ═════════════════════════════  SOBRE MÍ  ═════════════════════════════ -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-about-dark.svg">
  <img alt="Sobre mí" src="./assets/section-about-light.svg" width="100%">
</picture>

<table>
<tr>
<td width="56%" valign="top">

Hola 👋 Soy **Javier**. Vengo de la **auditoría IT** y construyo las herramientas de **IA** que la hacen más rápida, más fiable y más trazable.

Mi día a día: **IA aplicada** (RAG, LLMs, agentes, MCP, voz), webs en **Next.js**, APIs en **FastAPI** y todo desplegado en **Docker + Kubernetes**.

> 🔒 Mi trabajo vive en repos **privados**. Aquí enseño el *qué* y el *cómo*; las métricas de abajo lo incluyen de forma agregada.

</td>
<td width="44%" valign="top">

```ts
const javier = {
  role:   "Auditor IT × AI Builder",
  ai:     ["RAG", "LLMs", "Agentes", "MCP", "Voz"],
  web:    "Next.js 16 · React 19",
  api:    "FastAPI async",
  infra:  ["Docker", "Kubernetes", "Kong"],
  motto:  "si se repite, se automatiza",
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
    <img alt="IA aplicada, Next.js, FastAPI, Docker & K8s, Auditoría IT, Voz & Realtime" src="./assets/focus-light.svg" width="100%">
  </picture>
</div>

<!-- ═════════════════════════════  NEXIA  ════════════════════════════════ -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-nexia-dark.svg">
  <img alt="NexIA" src="./assets/section-nexia-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/flow-nexia-dark.svg">
  <img alt="Flujo de NexIA: apps y agentes → gateway → NexIA → guardrails → modelos" src="./assets/flow-nexia-light.svg" width="100%">
</picture>

**NexIA** es el middleware de IA corporativo que diseño y desarrollo: **un único contrato HTTP** por encima de proveedores de IA y almacenes vectoriales intercambiables, con seguridad, costes y trazabilidad aplicados igual en cada llamada.

<table>
<tr>
<td width="50%" valign="top">

**🧠 IA & RAG**
- Multi-proveedor con **routing, failover y circuit breaker**
- **RAG** con ingesta asíncrona e idempotente y embeddings por lotes
- Vector stores intercambiables: **pgvector · Redis Stack · ChromaDB · MongoDB**
- **Caché semántica** y filtros por metadatos
- **Evaluación de RAG**: recall@k, MRR, nDCG y LLM-as-judge

</td>
<td width="50%" valign="top">

**🛡️ Gobierno & Operación**
- **Guardrails** de entrada y salida, también en streaming
- **Presupuestos y costes** por consumidor y por usuario
- Trazas de cada llamada + métricas en **Prometheus**
- **Voz**: STT, TTS en streaming y sesiones *realtime* (WebRTC)
- 100% **async**, en **Docker** y desplegado en **Kubernetes (AKS)**

</td>
</tr>
</table>

<!-- ═════════════════════════════  AUDITORÍA + IA  ═══════════════════════ -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-audit-dark.svg">
  <img alt="Auditoría + IA" src="./assets/section-audit-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/flow-audit-dark.svg">
  <img alt="Flujo de auditoría continua: agentes → evidencias cifradas → consola central → validador IA → informe" src="./assets/flow-audit-light.svg" width="100%">
</picture>

Plataforma de **auditoría continua** de configuración y bastionado de dispositivos IT y de red, en la que he aprendido y aportado de punta a punta:

- 🛰️ **Agentes ligeros en Go** que recogen evidencias en los servidores auditados y las envían **cifradas** (Curve25519 + XSalsa20-Poly1305) por SFTP
- 🖥️ **Consola central** que consolida resultados: cumplimiento por tecnología e indicador, controles y **riesgo residual**, exportación de evidencias
- 🤖 **Validador con IA** que contrasta cada hallazgo con las **guías de bastionado oficiales** vía RAG y pide una **segunda opinión a un LLM** cuando el resultado no es concluyente → **menos falsos positivos**
- 🔌 **Gateway MCP** que da a asistentes de IA acceso a los datos de auditoría **con los permisos del usuario que pregunta**
- 🌉 **Túnel OnPrem → Kubernetes** para consumir un **LLM local** como un `Service` más del clúster, sin exponerlo a la red

<!-- ═════════════════════════════  TECH STACK  ═══════════════════════════ -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-stack-dark.svg">
  <img alt="Tech Stack" src="./assets/section-stack-light.svg" width="100%">
</picture>

<div align="center">

**Frontend**

<img src="https://skillicons.dev/icons?i=nextjs,react,ts,tailwind,vue&perline=10" alt="frontend">

**Backend & IA**

<img src="https://skillicons.dev/icons?i=python,fastapi,go,postgres,redis,mongodb&perline=10" alt="backend">

<img src="https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white" alt="OpenAI">
<img src="https://img.shields.io/badge/Azure_OpenAI-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white" alt="Azure OpenAI">
<img src="https://img.shields.io/badge/MCP-111111?style=for-the-badge&logo=anthropic&logoColor=white" alt="MCP">
<img src="https://img.shields.io/badge/pgvector-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" alt="pgvector">
<img src="https://img.shields.io/badge/ElevenLabs-000000?style=for-the-badge&logo=elevenlabs&logoColor=white" alt="ElevenLabs">

**Infra & DevOps**

<img src="https://skillicons.dev/icons?i=docker,kubernetes,azure,prometheus,githubactions,linux&perline=10" alt="infra">

<img src="https://img.shields.io/badge/Kong-003459?style=for-the-badge&logo=kong&logoColor=white" alt="Kong">
<img src="https://img.shields.io/badge/Helm-0F1689?style=for-the-badge&logo=helm&logoColor=white" alt="Helm">
<img src="https://img.shields.io/badge/KEDA-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white" alt="KEDA">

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
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/JGandiaC/JGandiaC/output/snake-dark.svg">
    <img alt="Animación de contribuciones" src="https://raw.githubusercontent.com/JGandiaC/JGandiaC/output/snake-light.svg" width="100%">
  </picture>
  <sub>Estadísticas agregadas (públicas + privadas) · se regeneran cada día con GitHub Actions</sub>
</div>

<!-- ═════════════════════════════  AHORA MISMO  ══════════════════════════ -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-now-dark.svg">
  <img alt="Ahora mismo" src="./assets/section-now-light.svg" width="100%">
</picture>

- 🧠 Evolucionando **NexIA**: RAG más barato y medible, voz y agentes en tiempo real
- ⚡ Construyendo frontales en **Next.js 16** para herramientas de auditoría con IA
- 🔌 Conectando asistentes de IA a datos reales vía **MCP**, con permisos por usuario
- ☸️ Desplegando todo en **Kubernetes** con Kong, Helm y autoescalado con KEDA

<details>
<summary><b>⚙️ Cómo trabajo</b></summary>
<br>

| Principio | En la práctica |
|---|---|
| **Mentalidad de auditor** | Trazabilidad y evidencia en todo lo que construyo |
| **IA con control** | Guardrails, costes y evaluación medible, no magia |
| **Seguridad por defecto** | OAuth2, cifrado y mínimo privilegio desde el día uno |
| **Automatizar lo repetible** | Scripts, pipelines y despliegues reproducibles |

</details>

<!-- ═════════════════════════════  CONTACTO  ═════════════════════════════ -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-contact-dark.svg">
  <img alt="Conecta" src="./assets/section-contact-light.svg" width="100%">
</picture>

<div align="center">

<!-- ✏️ Añade tus enlaces descomentando y sustituyendo TODO:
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
