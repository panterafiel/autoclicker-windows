# Autoclicker para Windows 11

Autoclicker sencillo con interfaz gráfica. Permite automatizar el click izquierdo del ratón, activándolo y desactivándolo con una tecla configurable, y ajustando la velocidad de click.

## Características

- Interfaz gráfica (tkinter), sin consola.
- Activar/desactivar con una tecla, detectada automáticamente (pulsa "Detectar tecla").
- Velocidad de click configurable (clicks por segundo).
- Ventana redimensionable.
- El click se realiza en la posición actual del ratón.

## Requisitos

- Windows 10/11
- Python 3.9 o superior

## Instalación

```bash
pip install keyboard pywin32
```

## Uso

```bash
python autoclicker.py
```

1. Coloca el ratón sobre el botón que quieras pulsar.
2. Pulsa la tecla configurada (por defecto `F6`) para activar o desactivar el autoclicker.
3. Ajusta la velocidad (clicks por segundo) desde la interfaz.

> **Nota:** ejecuta la terminal o el `.exe` como Administrador. La librería `keyboard` necesita ese permiso para detectar la tecla globalmente en Windows.

## Generar un ejecutable (.exe)

Puedes generar un `.exe` independiente que no necesita Python instalado:

```bash
pip install pyinstaller
pyinstaller --onefile --noconsole --name Autoclicker autoclicker.py
```

El ejecutable resultante estará en `dist/Autoclicker.exe`.

También puedes usar el script incluido `generar_exe.bat`, que automatiza estos pasos (instala dependencias y compila) con doble clic.

## Advertencia de antivirus

Es normal que Windows Defender u otros antivirus marquen como sospechoso el `.exe` generado, ya que simula clicks de ratón y detecta teclas globalmente. Esto ocurre con la mayoría de autoclickers y no significa que el programa sea malicioso.

## Licencia

Este proyecto se distribuye bajo la **PolyForm Noncommercial License 1.0.0**.

- Puedes usarlo, modificarlo y compartirlo libremente para cualquier fin **no comercial**.
- **No está permitida la reventa** ni el uso con ánimo de lucro.
- Si una empresa u organización quiere usarlo comercialmente, debe solicitar una licencia comercial contactando con el autor.

Ver el archivo `LICENSE` para el texto completo.
