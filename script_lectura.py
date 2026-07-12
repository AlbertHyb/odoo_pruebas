import xmlrpc.client
import os
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("url")
db = os.getenv("db")
username = os.getenv("username")
api_key = os.getenv("api_key")
common = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/common")
uid = common.authenticate(db, username, api_key, {})
models = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/object")

# 1. Encontrar el nombre técnico real del campo custom en producción
field_ids = models.execute_kw(db, uid, api_key, 'ir.model.fields', 'search',
                              [[['model', '=', 'purchase.order'], ['name', 'like', 'x_studio_'], ['ttype', '=', 'many2one']]])
fields = models.execute_kw(db, uid, api_key, 'ir.model.fields', 'read',
                           [field_ids, ['name', 'field_description', 'relation']])

print("=== Campos custom Many2one encontrados en purchase.order ===")
for f in fields:
    print(
        f"  name: {f['name']}  |  etiqueta: {f['field_description']}  |  relación: {f['relation']}")

# 2. Encontrar la vista de Studio del formulario de purchase.order
view_ids = models.execute_kw(db, uid, api_key, 'ir.ui.view', 'search',
                             [[['model', '=', 'purchase.order'], ['name', 'ilike', 'studio']]])
views = models.execute_kw(db, uid, api_key, 'ir.ui.view', 'read',
                          [view_ids, ['id', 'name', 'arch']])

print("\n=== Vistas Studio encontradas en purchase.order ===")
for v in views:
    print(f"\nID: {v['id']}  -  {v['name']}")
    print(v['arch'])

    # 3. Respaldo local del arch original (uno por vista, por si acaso)
    backup_file = f"backup_arch_view_{v['id']}.xml"
    with open(backup_file, "w", encoding="utf-8") as f:
        f.write(v['arch'])
    print(f"--> Respaldo guardado en: {backup_file}")
