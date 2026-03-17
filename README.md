# Plus99 - Gmail Dot Variator

Una herramienta de línea de comandos para generar todas las variaciones posibles de un correo de Gmail mediante la inserción estratégica de puntos (.) en la parte local del mismo, y exportar dichas variaciones a un archivo Excel.

## Características

- ✅ **Generación Exhaustiva**: Crea el conjunto completo de 2^(n-1) combinaciones
- ✅ **Validación Robusta**: Asegura que la entrada sea un correo de Gmail válido
- ✅ **Experiencia de Usuario Clara**: Mensajes informativos, advertencias y resumen final
- ✅ **Eficiencia y Manejo de Límites**: Advertencia proactiva para combinaciones grandes
- ✅ **Salida Estructurada**: Archivo Excel limpio y bien formateado
- ✅ **Modo Interactivo**: Solicita correo y ruta de salida al usuario
- ✅ **ASCII Art**: Diseño atractivo al iniciar el programa
- ✅ **Opciones de Línea de Comandos**: --force, --verbose, --output

## Requisitos

- Python 3.9+
- Dependencias:
  - openpyxl>=3.0.0
  - click>=8.0.0
  - pydantic>=2.0.0
  - colorama>=0.4.0
  - tqdm>=4.60.0

## Instalación

```bash
# Clonar el repositorio
git clone https://github.com/rouchNull/plues99.git
cd plues99

# Instalar dependencias
pip install -r requirements.txt
```

## Uso

### Modo Interactivo (Recomendado)

```bash
python main.py
```

El programa le pedirá:
1. **Ingrese su correo de Gmail**: Ej: `usuario@gmail.com`
2. **Ingrese la ruta de salida para el Excel**: 
   - Deje vacío para usar un nombre generado automáticamente
   - O especifique una ruta completa: `/ruta/mi_archivo.xlsx`

### Uso con Opciones

```bash
# Forzar ejecución (ignorar advertencias de combinaciones grandes)
python main.py -f

# Modo verbose (con información detallada y barra de progreso)
python main.py -v

# Especificar ruta de salida predeterminada
python main.py -o ./documentos/

# Combinar opciones
python main.py -f -v -o ~/Downloads/
```

## Ejemplos

### Ejemplo Básico

```
$ python main.py

    ____                        __  __                                  
   / __ \___  _________  ____  / /_/ /_  __  ______  ____  ____  _____
  / /_/ / _ \/ ___/ __ \/ __ \/ __/ __ \/ / / / __ \/ __ \/ __ \/ ___/
 / ____/  __/ /  / /_/ / / / / /_/ / / / /_/ / / / / / / / / / (__  ) 
/_/    \___/_/  / .___/_/ /_/\__/_/ /_/\__,_/_/ /_/_/ /_/_/ /_/____/  
               /_/                                                       
                 x.xx@plus99.com

Ingrese su correo de Gmail: test@gmail.com
Ingrese la ruta de salida para el Excel (deje vacío para usar un nombre generado automáticamente): 
Validando entrada...
Entrada validada exitosamente.
Nombre de usuario base: test
Dominio: gmail.com
Número de combinaciones: 8
Generando variaciones...
Exportando a Excel...
Writing data to Excel...
Writing rows:   0%|          | 0/8 [00:00<?, ?it/s]
Writing rows: 100%|##########| 8/8 [00:00<00:00, 71240.83it/s]
Excel file saved successfully to C:\ruta\actual\variaciones_test_20260316_192142.xlsx
¡Éxito!
Generadas 8 variaciones de correo.
Guardado en: C:\ruta\actual\variaciones_test_20260316_192142.xlsx
```

### Ejemplo con Correo que Contiene Puntos

```
Ingrese su correo de Gmail: juan.perez@gmail.com
...
Nombre de usuario base: juanperez
Dominio: gmail.com
Número de combinaciones: 128
...
```

## Estructura del Proyecto

```
plus99/
├── main.py              # Punto de entrada de la aplicación
├── input_handler.py     # Validación y procesamiento de entrada
├── combination_engine.py # Generación de combinaciones (algoritmo bitmask)
├── exporter.py          # Exportación a Excel con openpyxl
├── requirements.txt     # Dependencias del proyecto
└── README.md            # Este archivo
```

## Detalles Técnicos

### Validación de Entrada
- Verifica formato general de email con expresión regular
- Confirma que el dominio sea `gmail.com` o `googlemail.com`
- Elimina puntos existentes en la parte local para obtener el "username base"
- Valida que el username base contenga solo caracteres alfanuméricos
- Verifica permisos de escritura en el directorio de salida

### Generación de Combinaciones
- Utiliza algoritmo de máscara de bits (bitmask)
- Para un username de longitud n, genera 2^(n-1) variaciones
- Implementado como generador para eficiencia de memoria
- Ejemplo: Para "test" (4 caracteres): 2^3 = 8 variaciones

### Exportación a Excel
- Utiliza la biblioteca openpyxl
- Hoja titulada "Variaciones"
- Encabezado en negrita: "Correo Electrónico Generado"
- Una variación por fila en formato `[username]@gmail.com`
- Ancho de columna ajustado para mejor visualización

## Notas Importantes

⚠️ **Límite de Combinaciones**: 
- Un username de 10 caracteres genera 512 variaciones
- Un username de 15 caracteres genera 16,384 variaciones  
- Un username de 20 caracteres genera 524,288 variaciones
- El programa advertirá automáticamente para >50,000 combinaciones

📁 **Nombre de Archivo Automático**:
Cuando no se especifica ruta de salida: `variaciones_[username]_[YYYYMMDD_HHMMSS].xlsx`

🎨 **Personalización**:
El ASCII art muestra `x.xx@plus99.com` como marca distintiva del proyecto.

## Licencia

Este proyecto está licenciado bajo la Licencia MIT - vea el archivo [LICENSE](LICENSE) para más detalles.

## Contacto

Para preguntas o sugerencias, por favor abra un issue en el repositorio de GitHub.

---

Desarrollado con ❤️ utilizando Python y las mejores prácticas de desarrollo de CLI.