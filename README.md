# Kiss of Murder (MSX2) en castellano

Traducción no oficial al castellano de **J.B. Harold – Kiss of Murder: another story of Manhattan Requiem** (キス・オブ・マーダー 殺意の接吻, Riverhill Soft, 1988), la aventura policiaca de MSX2.

La traducción convierte el juego de disco en una MegaROM ASCII16 de 1 MB, que funciona sin disquetera.

El repositorio **no contiene ningún disco ni ninguna ROM**, ni originales ni traducidos. Contiene un parche para tu propia copia del disco japonés, una solución completa y las fuentes de la traducción.

## Capturas

Versión traducida (v1.0) en openMSX, con un Sony HB-F900.

| | |
|---|---|
| ![Presentación](capturas/01_presentacion.png) | ![Wall Street](capturas/02_juego.png) |
| Presentación | Wall Street |
| ![Lista de barrios](capturas/03_lista.png) | ![Pantalla «Señalar culpable»](capturas/04_descanso.png) |
| Lista de barrios | Descanso: señalar culpable |
| ![Confesión final](capturas/05_final.png) | |
| Confesión final | |

## El disco necesario

El parche parte de esta imagen del disco japonés (720 KB). Es la única versión conocida:

| | |
|---|---|
| tamaño | 737.280 bytes |
| SHA-1 | `98a55569e0c84b8d07e87267e09ab265adc218d2` |
| SHA-256 | `546c97983f9fdf4570a4b9fd76af7e5cb7d3b94b7226d9e0fe83d47d30afeb7e` |
| CRC32 | `910ca5da` |

## Cómo aplicar el parche

Hay dos parches con el mismo resultado. El más sencillo es el BPS, que se aplica directamente al disco.

### Parche BPS (recomendado)

1. Descarga `KissOfMurder_ES.bps` de la [Release v1.0](https://github.com/araubi/Kiss_of_Murder_Castellano/releases) o de la carpeta `parche/`.
2. Abre [Rom Patcher JS](https://www.marcrobledo.com/RomPatcher.js/) en el navegador, o usa [Floating IPS](https://github.com/Alcaro/Flips).
3. Elige el disco (`.dsk`) como ROM y `KissOfMurder_ES.bps` como parche. Aplica el parche.
4. Cambia la extensión del resultado de `.dsk` a `.rom`. Por ejemplo, `kiss_of_murder (patched).dsk` pasa a `KissOfMurder_ES.rom`.

Las dos herramientas comprueban la suma del disco y rechazan un disco distinto.

### Parche IPS

El formato IPS no puede mover datos, así que este parche no se aplica al disco directamente. Se aplica a una imagen de 1 MB llena de bytes FFh, con el disco copiado en la posición 4000h. El script incluido prepara esa imagen, aplica el parche y comprueba las sumas antes y después:

    python3 herramientas/aplica_ips.py kiss_of_murder.dsk parche/KissOfMurder_ES.ips KissOfMurder_ES.rom

El resultado es una MegaROM ASCII16 de 1 MB:

| | |
|---|---|
| tamaño | 1.048.576 bytes |
| SHA-1 | `23bb55eac98891a75d6bd0de3f83471368600090` |
| SHA-256 | `cacd1b8bfa091a864ca830fb1d0423095daf00bef694fd498ee970f7321a8ac4` |
| CRC32 | `a2e73074` |

## Cómo jugar

- **Máquina:** MSX2 o superior. No necesita disquetera.
- **openMSX:** `openmsx -machine Sony_HB-F900 -cart KissOfMurder_ES.rom`. openMSX reconoce el mapper (ASCII16) sin elegirlo a mano.
- **Controles:**
  - Al empezar, el juego pregunta el mando. Pulsa 2 para teclado o joystick.
  - Los cursores (o el joystick) mueven el cursor. ESPACIO, Z o el botón 1 eligen.
  - RETURN, X o el botón 2 cancelan una lista.
  - Los mensajes que piden «RETURN!!» solo avanzan con RETURN.
- **Guardar:** la ROM no puede escribir en disco. La orden de guardar no hace nada. Usa los savestates del emulador.

## Qué está traducido

- Todas las frases del juego: diálogos, preguntas, registros, confesiones y el final.
- Los menús, barrios, lugares, personas, temas y pruebas.
- La pantalla del mando.
- La pantalla de descanso: «Análisis del caso» y «Señalar culpable».

La presentación ya está en inglés en el original y no cambia.

Todo el texto sale con una fuente latina de 8×11 puntos, en 40 columnas y 5 líneas. Las listas tienen columnas de 150 puntos y resaltan hasta 18 letras.

## Guías

- [docs/solucion.pdf](docs/solucion.pdf): solución completa en 30 fases y el desenlace paso a paso, hasta la confesión de Dennis Holdman y la pantalla «END». Incluye las reglas del juego que no están a la vista.
- [docs/notas_tecnicas.md](docs/notas_tecnicas.md): estructura del disco, formato del texto y método de la traducción.

## Pruebas

- Un jugador automático recorrió la ciudad en openMSX (Sony HB-F900) y probó todas las opciones de cada sitio y de cada persona. El desenlace se jugó con el teclado hasta la pantalla «END».
- Las listas de 2 ventanas y la pantalla de descanso se comprobaron una a una.
- openMSX reconoce el mapper ASCII16 de la ROM traducida sin elegirlo a mano.

**Defecto del original:** el dibujo del jarrón y el fondo de la pantalla «END» salen con rayas verticales. Pasa igual con el disco japonés en openMSX, así que no es un fallo de la traducción.

**Sin comprobar:** máquinas reales, MSX turbo R y OCM. El banco 0 tiene escrituras de relleno en 77FFh para que los emuladores reconozcan el mapper ASCII16. En un OCM, puede ser necesario cargarla con `mglocm /f`.

## Contenido

- `parche/KissOfMurder_ES.bps`: el parche, del disco a la ROM traducida.
- `parche/KissOfMurder_ES.ips`: el mismo parche en IPS, de la imagen base a la ROM traducida.
- `herramientas/aplica_ips.py`: prepara la imagen base, aplica el parche y comprueba las sumas.
- `herramientas/crea_ips.py`: crea el parche IPS a partir del disco y de la ROM traducida.
- `herramientas/crea_bps.py`: crea el parche BPS y lo comprueba.
- `fuentes/hazlo.sh`: genera la ROM traducida a partir del disco.
- `fuentes/es/build_es.py`: monta la MegaROM traducida.
- `fuentes/es/trad/k*.txt`: la traducción, con el formato `POSICIÓN|texto`. La posición es la de la frase original en el disco.
- `fuentes/es/fuente_es.py`: la fuente latina de 8×11.
- `fuentes/rom/*.asm`, `fuentes/rom/*.inc`: el cargador del cartucho, el BDOS propio, el lector de frases y las rutinas de las listas.
- `fuentes/rom/saca_blobs.py`: saca del parche tres zonas de RAM del entorno Disk BASIC que necesita el cargador.
- `docs/`: guías y notas técnicas.

## Cómo generar la ROM

Necesitas Python 3, [Pillow](https://python-pillow.org/) y [pasmo](https://pasmo.speccy.org/). Si pasmo no está en el PATH, pon su ruta en la variable de entorno `PASMO`.

    sh fuentes/hazlo.sh kiss_of_murder.dsk KissOfMurder_ES.rom
    python3 herramientas/crea_ips.py kiss_of_murder.dsk KissOfMurder_ES.rom KissOfMurder_ES.ips
    python3 herramientas/crea_bps.py kiss_of_murder.dsk KissOfMurder_ES.rom KissOfMurder_ES.bps

El resultado es idéntico byte a byte a la ROM de la tabla anterior.

## Créditos

- **Juego original:** Riverhill Soft, 1988.
- **Traducción, fuente, rutinas, guías y herramientas:** araubi, con la ayuda de Claude (Anthropic). La fuente y las rutinas vienen de la traducción de [Manhattan Requiem](https://github.com/araubi/Manhattan_Requiem_Angels_Flying_in_the_Dark_Castellano).
- **Ensamblador:** pasmo, de Julián Albo.
- **Emulador de pruebas:** openMSX, del equipo de openMSX.

## Licencias y avisos

- **Herramientas** (`herramientas/`, `fuentes/hazlo.sh`, `fuentes/es/build_es.py`, `fuentes/rom/saca_blobs.py`): [MIT](LICENSE).
- **Traducción, fuente, rutinas, parche y documentación** (este README, `docs/`, `capturas/`, `parche/`, `fuentes/es/trad/`, `fuentes/es/fuente_es.py`, `fuentes/rom/*.asm`, `fuentes/rom/*.inc`): [CC BY-NC-SA 4.0](LICENSE-DOCS).
- **Juego original:** *J.B. Harold – Kiss of Murder* es obra de Riverhill Soft. Sus derechos pertenecen a sus titulares. Este proyecto no distribuye el juego, ni original ni modificado, y no reclama ningún derecho sobre él. Es un homenaje sin ánimo de lucro, sin relación con los titulares. Se retirará si ellos lo piden.
