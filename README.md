# sistema de usuarios para NUAM

Este inicio de aplicacion tiene los gestion de usuarios.

Regsitro y tal. Una vez registrados el admin
tiene un panel en el admin para aprobar o denegar la cuenta
y asi poder utilizar la plataforma.

\*\* Estructura del proyecto recomendada:
carpeta_del_proyecto/
│
├── .gitignore
├── README.md
├── requirements.txt
├── entorno/
└── nuam/

## 📦 Instalación

1. Crea una carpeta en tu escritorio llamada evaluacion2

2. abre el cmd en esta carpeta y clona el repositorio:

```bash
git clone https://github.com/GeraSepu/Nuam.git
```

3. cd Nuam

4. Crear un entorno virtual.
   (ej windows: python -m venv entorno)
   (ej linux: python3 -m venv entorno)

5. Activar entorno:
   -windows: entorno\Scripts\activate
   -mac/linux: source entorno/bin/activate

6. Instalar dependencias: pip install -r requirements.txt

7. cd nuam

8. Migrar base de datos: python manage.py migrate

9. Ejecutar servidor: python manage.py runserver
