# Profile README — guía

Perfil de GitHub animado, generado por código. Muestra **qué haces** y **cuánto**, sin exponer nombres ni enlaces de proyectos.

## Estructura

```
profile.json              ← ÚNICO sitio a editar: nombre, roles, áreas, colores
scripts/build_assets.py   ← hero, títulos de sección, tarjetas, footer (SVG animados)
scripts/build_stats.py    ← stats vivas: contribuciones, commits, racha, lenguajes
assets/                   ← SVGs generados (dark + light)
README.md                 ← lo que GitHub muestra en tu perfil
.github/workflows/        ← regenera todo a diario + animación "snake"
```

## Publicar (una vez)

1. Crea el repo **público** `JGandiaC/JGandiaC` (mismo nombre que tu usuario → GitHub lo usa como perfil).
2. Sube este directorio:
   ```bash
   git init -b main && git add . && git commit -m "feat: profile"
   git remote add origin git@github.com:JGandiaC/JGandiaC.git && git push -u origin main
   ```
3. **Token para incluir trabajo privado** (recomendado):
   - GitHub → Settings → Developer settings → Fine-grained tokens → *All repositories*, permisos **Contents: read** y **Metadata: read**.
   - En el repo: Settings → Secrets → Actions → `PROFILE_TOKEN`.
   - Sin token, las stats solo cuentan lo público.
4. Settings → Actions → General → *Workflow permissions* → **Read and write**.
5. Actions → *Update profile* → **Run workflow** (crea la rama `output` con la serpiente).
6. Opcional: en tu perfil → *Contribution settings* → activa **Private contributions**.

## Personalizar

- Textos/colores → `profile.json`, luego `python3 scripts/build_assets.py`.
- Stats en local → `GH_TOKEN=$(gh auth token) python3 scripts/build_stats.py`.
- Enlaces de contacto, trayectoria y "Sobre mí" → busca `TODO` / `✏️` en `README.md`.
- Iconos del stack → IDs de <https://skillicons.dev>.

## Privacidad

`build_stats.py` solo renderiza agregados (totales, % de lenguajes, rachas). Ningún nombre, descripción ni URL de repositorio sale en los SVG.
