# AGENTS.md

Instrucciones para agentes de IA que trabajen en este repositorio.

## Descripción del proyecto

Pequeño proyecto de aprendizaje de Python con ejercicios independientes. Cada archivo `.py` es un ejemplo autocontenido que se ejecuta directamente (no hay paquetes ni módulos complejos).

## Estructura

| Archivo | Contenido |
|---------|-----------|
| `hola.py` | Salida básica por consola (`print`). |
| `argumentos.py` | Funciones con argumentos por defecto y argumentos nombrados. |
| `diccionario.py` | Creación y recorrido de diccionarios con `.items()`. |
| `funcion.py` | Funciones con anotaciones de tipo y docstring. |
| `lista.py` | Operaciones con listas: `append`, `len`, indexado y media. |
| `main.py` | Punto de entrada con `if __name__ == "__main__":`. |
| `testcasting.py` | Conversión de tipos con `str()` e `int()`. |
| `requirements.txt` | Dependencias del entorno (ver nota de codificación). |
| `.venv/` | Entorno virtual de Python. **No editar ni versionar.** |

## Convenciones

- Los nombres de variables y funciones están en **español** (`saluda`, `con_descuento`, `notas`, `alumno`).
- Los mensajes de salida también están en español.
- Se usan **f-strings** para formatear texto.
- Los archivos son independientes: no importar entre ellos salvo que se pida explícitamente.
- Estilo general: PEP 8, indentación de 4 espacios.

## Cómo ejecutar

```powershell
# Activar el entorno virtual
.\.venv\Scripts\Activate.ps1

# Ejecutar un ejercicio
python hola.py
```

Las dependencias están en `requirements.txt` (pytest, colorama, Pygments, etc.).

## Notas importantes

- **`requirements.txt` está codificado en UTF-16 LE con BOM** (`FF FE`). Herramientas que asuman UTF-8 lo detectarán como binario. Usa `Get-Content -Encoding Unicode` en PowerShell o `encoding='utf-16'` en Python para leerlo.
- En `testcasting.py` la variable `x` se reasigna de `int` a `str`. Es válido en Python, pero tenlo en cuenta al refactorizar.
- Antes de modificar archivos existentes, léelos: pueden ser ejercicios didácticos donde el estilo simple es intencionado.
- No instalar dependencias ni ejecutar scripts automáticamente salvo que se solicite.
