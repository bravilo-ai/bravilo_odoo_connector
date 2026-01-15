# Instrucciones para Publicar tu Módulo Odoo (v18.0)

Sigue estos pasos para subir tu módulo a un repositorio Git y prepararlo para la Odoo App Store o Odoo.sh.

## 1. Inicializar Git

Abre tu terminal en la carpeta del módulo:

```bash
cd odoo-app/bravilo_odoo_connector
git init
git checkout -b 18.0  # Odoo requiere que la rama se llame igual que la versión (18.0)
```

## 2. Preparar el repositorio

Agrega un `.gitignore`:

```bash
echo "*.pyc" > .gitignore
echo "__pycache__/" >> .gitignore
echo ".DS_Store" >> .gitignore
```

## 3. Hacer Commit y Push

```bash
git add .
git commit -m "Versión inicial del conector Bravilo AI 18.0"

# Conecta con tu repositorio remoto
# Reemplaza URL_DEL_REPO con la url de tu repo en GitHub
git remote add origin URL_DEL_REPO 
git push -u origin 18.0
```

## 4. Acceso para Odoo (Repositorios Privados)

Si tu repositorio en GitHub es **Privado**:

1.  Ve a **Settings** > **Collaborators** en GitHub.
2.  Invita al usuario: `online-odoo`.
3.  Dale permisos de **Read** (Lectura).

## 5. Publicar en la App Store

1.  Ve a [apps.odoo.com](https://apps.odoo.com).
2.  Registra tu repositorio.
3.  Indica la rama `18.0`.
4.  Odoo escaneará el módulo automáticamente.

---
**IMPORTANTE:** Asegúrate de que `banner.png` e `icon.png` estén en `static/description/` antes de subirlo.
