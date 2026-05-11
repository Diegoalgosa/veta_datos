VETA DATOS - WEB SUPER PROFESIONAL

Incluye:
- Botones de cotización funcionales que llenan el paquete seleccionado y guardan solicitudes en la base de datos.
- Página web profesional y responsiva.
- Logo e imagen corporativa de Veta Datos.
- Catálogo de productos y servicios conectado a base de datos SQLite.
- Panel administrativo de Django.
- Paquetes de implementación.
- Modelo Canvas resumido.
- Partnership.
- Capacitación.
- Contacto: vetadatos@hotmail.com
- Redes sociales: Facebook e Instagram con iconos y enlaces.

PASOS EN WINDOWS:
1. Descomprime el ZIP.
2. Abre CMD dentro de la carpeta veta_datos_web_super_profesional.
3. Ejecuta:
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py seed_data
   python manage.py runserver

4. Abre:
   http://127.0.0.1:8000/

ADMIN:
http://127.0.0.1:8000/admin/
Usuario: admin
Contraseña: admin12345

PARA RENDER:
Build Command:
pip install -r requirements.txt && python manage.py migrate && python manage.py seed_data && python manage.py collectstatic --noinput

Start Command:
gunicorn veta_web.wsgi
