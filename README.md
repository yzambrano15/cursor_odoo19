# 🚀 Entorno de Desarrollo Odoo 19

¡Bienvenido a tu entorno de desarrollo para **Odoo 19**! Este repositorio está pre-configurado para que puedas escribir módulos personalizados y ver los cambios en tiempo real sin complicaciones.

---

## 🛠️ Requisitos Previos

Asegúrate de tener instalado y ejecutándose:
*   [Docker Desktop](https://www.docker.com/products/docker-desktop/) (debe estar abierto antes de iniciar Odoo).

---

## ⚡ Cómo Iniciar Odoo

Para iniciar el servidor de Odoo y la base de datos PostgreSQL, puedes usar cualquiera de los scripts incluidos según tu terminal:

### Opción A: Desde PowerShell (Recomendado)
Ejecuta el script:
```powershell
.\start.ps1
```

### Opción B: Desde la Consola de Comandos (CMD)
Ejecuta el script:
```cmd
start.bat
```

Ambos scripts harán lo siguiente:
1. Iniciarán los contenedores de Docker en segundo plano (`db` y `web`).
2. Abrirán los logs en tiempo real para que puedas ver lo que ocurre.
3. Te permitirán acceder a Odoo ingresando a: **[http://localhost:8069](http://localhost:8069)**

> [!TIP]
> Puedes presionar `Ctrl + C` en la terminal para dejar de ver los logs. **Los contenedores seguirán ejecutándose en segundo plano.** Para detenerlos por completo, usa: `docker compose down`.

---

## 📂 Estructura del Proyecto

*   [`custom_addons/`](file:///c:/Users/USUARIO/curso-odoo/cursor_odoo19/custom_addons): **Aquí es donde debes crear tus propios módulos.** Odoo cargará automáticamente cualquier carpeta colocada aquí.
*   [`odoo/`](file:///c:/Users/USUARIO/curso-odoo/cursor_odoo19/odoo): Clon oficial del código fuente de Odoo 19. **No modifiques esta carpeta.** Está aquí exclusivamente para que tu IDE (Cursor / VS Code) tenga autocompletado de código (`Go to Definition`, `Autocomplete`). Está ignorada en Git.
*   [`docker-compose.yml`](file:///c:/Users/USUARIO/curso-odoo/cursor_odoo19/docker-compose.yml): Configuración de servicios (Odoo + PostgreSQL).
*   [`start.ps1`](file:///c:/Users/USUARIO/curso-odoo/cursor_odoo19/start.ps1) y [`start.bat`](file:///c:/Users/USUARIO/curso-odoo/cursor_odoo19/start.bat): Scripts de inicio rápido.

---

## 💻 Autocompletado de Código (Cursor / VS Code)

Para que Cursor reconozca las dependencias de Odoo, ya hemos clonado el repositorio de Odoo 19. El editor indexará automáticamente el directorio `odoo/` y podrás importar:
```python
from odoo import models, fields, api
```
Puedes usar las teclas de acceso rápido (`Ctrl + Click` o `F12`) en cualquier modelo o campo de Odoo para navegar directamente al código fuente original y ver cómo está implementado en el núcleo de Odoo 19.

---

## 🔄 Modo Desarrollo y Recarga Automática

El contenedor de Odoo está configurado con la bandera `--dev=reload,qweb,xml`. Esto optimiza tu flujo de trabajo:
*   **Modificaciones en Python:** Al guardar un archivo Python, Odoo detectará el cambio y reiniciará su servidor en milisegundos de forma automática.
*   **Modificaciones en XML y Vistas:** Los cambios en vistas y plantillas QWeb se reflejarán inmediatamente al refrescar el navegador, sin necesidad de actualizar el módulo.

> [!WARNING]
> Si agregas nuevos modelos, nuevos campos en modelos existentes o cambias la estructura de la base de datos, deberás actualizar tu módulo desde la interfaz web de Odoo (en la sección **Apps**, activando el modo desarrollador) o usando el comando de actualización:
> `docker compose run --rm web odoo -u nombre_de_tu_modulo -d postgres`
