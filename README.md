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

1. Clonar el repositorio:

```bash
git clone https://github.com/GeraSepu/Nuam.git
```

2. cd carpeta_del_proyecto

3. Crear un entorno virtual. (ej: python -m venv entorno)

4. Activar entorno:
   -windows: entorno\Scripts\activate
   -mac/linux: source entorno/bin/activate

5. Instalar dependencias: pip install -r requirements.txt

6. Migrar base de datos: python manage.py migrate

7. Ejecutar servidor: python manage.py runserver
