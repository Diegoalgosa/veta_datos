from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name='Paquete',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nombre', models.CharField(max_length=80)),
                ('alcance', models.TextField()),
                ('soporte', models.TextField()),
                ('orden', models.PositiveIntegerField(default=1)),
            ],
            options={'ordering': ['orden']},
        ),
        migrations.CreateModel(
            name='Partner',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nombre', models.CharField(max_length=120)),
                ('categoria', models.CharField(max_length=90)),
                ('descripcion', models.TextField()),
            ],
        ),
        migrations.CreateModel(
            name='ProductoServicio',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nombre', models.CharField(max_length=140)),
                ('tipo', models.CharField(choices=[('Producto', 'Producto'), ('Servicio', 'Servicio')], max_length=20)),
                ('categoria', models.CharField(max_length=90)),
                ('enfoque', models.CharField(max_length=220)),
                ('descripcion', models.TextField()),
                ('valor', models.TextField()),
                ('beneficios', models.TextField(help_text='Separar beneficios con punto y coma')),
                ('tecnologias', models.CharField(max_length=220)),
                ('entregable', models.CharField(max_length=240)),
                ('nivel', models.CharField(default='Profesional', max_length=80)),
                ('destacado', models.BooleanField(default=False)),
            ],
        ),
        migrations.CreateModel(
            name='SolicitudCotizacion',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('paquete', models.CharField(max_length=80)),
                ('nombre_empresa', models.CharField(max_length=140)),
                ('contacto', models.CharField(max_length=120)),
                ('correo', models.EmailField(max_length=254)),
                ('telefono', models.CharField(blank=True, max_length=40)),
                ('necesidad', models.TextField()),
                ('fecha', models.DateTimeField(auto_now_add=True)),
            ],
        ),
    ]
