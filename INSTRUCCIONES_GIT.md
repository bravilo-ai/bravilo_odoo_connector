# Instrucciones para Publicar tu Módulo Odoo

Sigue estos pasos para subir tu módulo a un repositorio Git y prepararlo para la Odoo App Store o Odoo.sh.

## 1. Inicializar Git (Si aún no lo has hecho)

Abre tu terminal en la carpeta `odoo-app`:

```bash
cd /ruta/a/tu/odoo-app
git init
git checkout -b 19.0  # Odoo requiere que la rama se llame igual que la versión (16.0, 17.0, etc.)
```

## 2. Preparar el repositorio

Asegúrate de agregar un `.gitignore` para evitar subir archivos basura:

```bash
echo "*.pyc" > .gitignore
echo "__pycache__/" >> .gitignore
echo ".DS_Store" >> .gitignore
```

## 3. Hacer Commit y Push

```bash
git add .
git commit -m "Versión inicial del conector Bravilo AI 19.0"

# Conecta con tu repositorio remoto (GitHub/GitLab)
# Reemplaza URL_DEL_REPO con la url de tu repo nuevo
git remote add origin URL_DEL_REPO 
git push -u origin 19.0
```

## 4. Acceso para Odoo (Repositorios Privados)

Si tu repositorio en GitHub es **Privado** y quieres validarlo en la App Store o usarlo en Odoo.sh, debes dar acceso al usuario bot de Odoo:

1.  Ve a tu repositorio en GitHub.
2.  Entra a **Settings** > **Collaborators**.
3.  Haz clic en **Add people**.
4.  Busca e invita al usuario: `online-odoo`.
5.  Asegúrate de darle permisos de **Read** (Lectura) o Write si es necesario para Odoo.sh.

## 5. Publicar en la App Store

1.  Ingresa a tu cuenta de Odoo Apps (apps.odoo.com).
2.  Registra tu repositorio.
3.  Indica la rama `19.0`.
4.  Odoo escaneará el archivo `__manifest__.py` automáticamente y publicará el módulo.

---
**Nota sobre Imágenes:** Recuerda reemplazar `static/description/icon.png` y `banner.png` con tus imágenes reales antes de subirlo, ya que son la "cara" de tu producto en la tienda.
