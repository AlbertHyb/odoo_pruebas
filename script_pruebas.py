import xmlrpc.client
import re

url = "https://alfaprom8dejulio.odoo.com"
db = "alfaprom8dejulio"
username = "norma@financa.mx"
api_key = "a334913554aab7a87f585e32f8541a2c030373a1"

common = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/common")
uid = common.authenticate(db, username, api_key, {})
models = xmlrpc.client.ServerProxy(f"{url}/xmlrpc/2/object")

view_id = 3032
view = models.execute_kw(db, uid, api_key, 'ir.ui.view',
                         'read', [[view_id], ['arch']])[0]
arch = view['arch']

field_name = 'x_studio_many2one_field_5bh_1jt26ku3k'
new_domain = "[('parent_id','=',partner_id)]"

pattern = re.compile(
    r'(<field name="' + re.escape(field_name) + r'"[^>]*?domain=")[^"]*(")'
)
new_arch, count = pattern.subn(r'\g<1>' + new_domain + r'\g<2>', arch)

print("Reemplazos hechos:", count)

if count == 1:
    models.execute_kw(db, uid, api_key, 'ir.ui.view',
                      'write', [[view_id], {'arch': new_arch}])
    print("Vista actualizada correctamente")
else:
    print("No se encontró 1 coincidencia exacta, revisa:")
    print(new_arch)
