
# 🔧 Odoo Pruebas

Scripts de utilidad para interactuar con la API XML-RPC de Odoo. Permiten leer y modificar vistas, campos y configuraciones directamente desde Python, sin necesidad de acceder al backend de Odoo manualmente.

---

## 📌 ¿De qué trata este proyecto?

Este repositorio contiene scripts de prueba y automatización para manipular instancias de **Odoo** a través de su API XML-RPC oficial.

El caso de uso principal actual es la **modificación programática del dominio de un campo `Many2one`** en una vista personalizada de Odoo Studio, permitiendo filtrar registros relacionados dinámicamente (por ejemplo, contactos hijo de un partner).

---

## 🗂️ Estructura del proyecto

---

## ⚙️ ¿Qué hace `script_pruebas.py`?

1. **Autentica** contra la instancia de Odoo usando la API XML-RPC.
2. **Lee** el XML arquitectónico (`arch`) de una vista específica (`ir.ui.view`) por su ID.
3. **Busca** un campo concreto dentro del XML usando expresiones regulares.
4. **Reemplaza** el atributo `domain` del campo con un nuevo dominio dinámico.
5. **Escribe** los cambios de vuelta a Odoo si se encontró exactamente una coincidencia.

---

## 🚀 Requisitos y configuración

### Prerrequisitos

- Python 3.8+
- Acceso a una instancia de Odoo con API habilitada
- API Key de un usuario con permisos suficientes

### Instalación del entorno

```bash
# Crear entorno virtual
python -m venv venv

# Activar (Windows)
venv\Scripts\activate

# Activar (Linux/macOS)
source venv/bin/activate

url      = "https://tu-instancia.odoo.com"
db       = "nombre-de-base-de-datos"
username = "usuario@empresa.com"
api_key  = "tu-api-key-aqui"
