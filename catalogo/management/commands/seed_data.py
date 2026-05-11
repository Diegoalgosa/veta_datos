from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from catalogo.models import ProductoServicio, Paquete, Partner

class Command(BaseCommand):
    help = 'Carga datos iniciales del catálogo.'

    def handle(self, *args, **kwargs):
        ProductoServicio.objects.all().delete()
        Paquete.objects.all().delete()
        Partner.objects.all().delete()

        items = [
            ('VetaLog – Gestión de Inventarios de Alto Rendimiento','Producto','Inventarios inteligentes','Control absoluto de stock mediante arquitectura web sólida y segura.','Plataforma integral para centralizar mercancías, insumos y activos con entradas, salidas, usuarios, permisos y alertas de reabastecimiento.','Solución modular adaptable a la operación real del negocio, con información actualizada para tomar mejores decisiones.','Stock en tiempo real; Alertas automáticas; Control de usuarios; Importación y exportación de catálogos; Reportes operativos','Django · Python · SQL · Pandas · JavaScript','Sistema web privado con panel administrativo, base de datos y módulo de inventario.','Producto modular',True),
            ('Migración de Legado: Excel a Web','Servicio','Transformación digital','Transformación de hojas de cálculo frágiles en sistemas web robustos, seguros y escalables.','Servicio para migrar procesos administrativos basados en Excel hacia una plataforma web centralizada con validaciones y datos estructurados.','Elimina duplicidad, archivos dañados y dependencia de una sola persona, sustituyendo procesos manuales por flujos digitales confiables.','Base centralizada; Acceso desde navegador; Validaciones anti-error; Mayor seguridad; Menos tiempos administrativos','Django · SQL · Python · SSL · HTML/CSS/JS','Migración de lógica de negocio, estructura SQL y despliegue web funcional.','Servicio de ingeniería',True),
            ('Monitoreo de Fugas Financieras','Servicio','Auditoría técnica','Auditoría técnica y detección de discrepancias mediante análisis de datos masivos.','Implementación de algoritmos en Pandas para identificar anomalías, duplicados, inconsistencias y fugas de presupuesto.','Permite encontrar pérdidas invisibles y corregir errores lógicos que afectan la operación financiera.','Detección de duplicados; Análisis de anomalías; Limpieza de datos; Reporte técnico; Integridad financiera','Python · Pandas · SQL · PDF/Excel','Reporte técnico con base saneada, bitácora de errores y recomendaciones.','Auditoría técnica',True),
            ('Automatización de Reportes Empresariales','Servicio','Automatización','Generación automática de reportes operativos, financieros y administrativos.','Sustitución de reportes manuales por scripts capaces de generar archivos PDF o Excel de manera rápida, precisa y repetible.','Reduce errores humanos y libera tiempo administrativo al automatizar reportes recurrentes.','Reportes instantáneos; Ahorro de tiempo; PDF y Excel; Datos consistentes; Entregas periódicas','Python · Pandas · OpenPyXL · PDF','Módulo o script de reportes automatizados integrado al flujo de trabajo.','Servicio complementario',False),
            ('Tableros de Control en Tiempo Real','Servicio','Business Intelligence','Visualización de métricas críticas para dirección, finanzas e inventarios.','Dashboards con indicadores clave para monitorear ventas, movimientos, inventario, incidencias y resultados operativos.','Convierte datos dispersos en indicadores visuales fáciles de interpretar.','KPIs personalizados; Gráficas claras; Seguimiento en tiempo real; Visibilidad operativa; Mejor comunicación','Django · JavaScript · SQL · Python','Dashboard web con métricas, filtros y panel de consulta.','Módulo premium',False),
            ('APIs de Conexión Empresarial','Servicio','Integración','Conexión de Veta Datos con otros sistemas empresariales.','Creación de APIs para comunicar sistemas internos, bases de datos, catálogos, reportes o plataformas externas.','Evita recaptura de información y permite que los sistemas trabajen conectados.','Integración entre sistemas; Menos captura manual; Datos sincronizados; Escalabilidad técnica; Mayor eficiencia','Django REST · Python · JSON · SQL','API documentada con endpoints seguros y pruebas de integración.','Módulo técnico',False),
        ]
        for item in items:
            ProductoServicio.objects.create(nombre=item[0], tipo=item[1], categoria=item[2], enfoque=item[3], descripcion=item[4], valor=item[5], beneficios=item[6], tecnologias=item[7], entregable=item[8], nivel=item[9], destacado=item[10])

        Paquete.objects.create(nombre='Esencial', alcance='Ideal para pequeñas empresas que quieren dejar Excel. Incluye catálogo digital, migración inicial de datos, base SQLite/SQL, panel administrativo, diseño responsivo y carga de hasta 1000 registros.', soporte='7 días de soporte posterior, 1 sesión de capacitación básica, respaldo inicial y guía de uso. Precio estimado: $8,500 MXN.', orden=1)
        Paquete.objects.create(nombre='Avanzado', alcance='Ideal para empresas en crecimiento. Incluye todo el paquete Esencial + validaciones anti-error, reportes automáticos en PDF/Excel, roles de usuario, dashboards básicos y carga de hasta 5000 registros.', soporte='30 días de soporte, 2 sesiones de capacitación, revisión de fórmulas históricas de Excel y ajustes menores. Precio estimado: $18,500 MXN.', orden=2)
        Paquete.objects.create(nombre='Premium', alcance='Ideal para operaciones críticas. Incluye todo el paquete Avanzado + API de conexión, dashboards en tiempo real, auditoría de fugas financieras, módulos personalizados y escalabilidad para múltiples sucursales.', soporte='60 días de soporte prioritario, acompañamiento personalizado, monitoreo de integridad y mejoras evolutivas iniciales. Precio estimado: $35,000 MXN.')

        Partner.objects.create(nombre='Cloud Storage Providers', categoria='Infraestructura', descripcion='Aliados de almacenamiento, respaldos y disponibilidad para mantener información segura.')
        Partner.objects.create(nombre='Contadores y administradores del cliente', categoria='Conocimiento de negocio', descripcion='Validan reglas de negocio, fórmulas, reportes y criterios financieros.')
        Partner.objects.create(nombre='Comunidad Django / Python', categoria='Tecnología abierta', descripcion='Ecosistema tecnológico que asegura vigencia, estabilidad y crecimiento del software.')

        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'vetadatos@hotmail.com', 'admin12345')
        self.stdout.write(self.style.SUCCESS('Datos cargados. Admin: admin / admin12345'))
