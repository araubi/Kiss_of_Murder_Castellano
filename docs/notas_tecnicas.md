# Kiss of Murder (MSX2): notas técnicas

Estructura del disco japonés y método de la traducción. Las posiciones son del disco indicado en el README.

## 1. El disco

El disco no tiene FAT. El juego lee sectores con el BDOS (llamada F37Dh, funciones 1Ah y 2Fh) y nunca escribe.

| Sectores | Contenido |
|---|---|
| 0 | Arranque: lee los sectores 6-13 en 4000h y salta a 4600h |
| 1-4 | Controlador de música FM, solo si hay MSX-MUSIC |
| 6-13 | Cargador y presentación |
| 16-66 | Programa principal, en RAM 0100h-66FFh |
| 64-68 | Pantalla de descanso, en 6000h |
| 74-97 | Datos de cada capítulo |
| 124-128 | Mensajes comunes, en RAM 6E00h |
| 128-247 | Seis bancos de mensajes, en RAM 771Ah. El sexto es el final |
| 248-268 | Fuentes: 240 glifos y 256 kanji |
| 270 en adelante | Imágenes de los lugares y las caras |

- La tabla de bancos de mensajes está en 11EAh. Cada entrada tiene 6 bytes: sector + 1, longitud y desplazamiento.
- Las fuentes van a la VRAM, en D400h y E8A0h. Cada glifo tiene 16×11 puntos (22 bytes) y los bits van en el orden 7,3,6,2,5,1,4,0.

## 2. El texto original

| Código | Significado |
|---|---|
| 00h-EFh | Glifo de la fuente 1 |
| F0h-F7h | Los 8 primeros kanji de la fuente 2 |
| F8h-FCh | Vienen 1-5 kanji de la fuente 2 |
| FDh | Abre comillas; se cierran al final de la cadena |
| FEh nn | Palabra nn del diccionario (RAM 3477h) |
| FFh | Fin de cadena |

El juego tiene unas 2.090 cadenas. Los mensajes de cada banco se cuentan con FFh a continuación de los 255 comunes.

## 3. La MegaROM

La traducción convierte el disco en una MegaROM ASCII16 de 1 MB:

- **Banco 0:** cargador del cartucho (`fuentes/rom/km_megarom_es.asm`). Busca la RAM, prepara el entorno de Disk BASIC, carga el arranque del disco en 4000h y salta a 4600h, como el disco.
- **Bancos 1-45:** la imagen del disco, desde la posición 4000h de la ROM, con los cambios de la traducción.
- **Banco 51:** la tabla de frases.
- **Bancos 52-58:** el texto en castellano.
- **Bancos 46-50 y 59-63:** libres.

El cargador instala un **BDOS propio en DC20h** que atiende las funciones 1Ah y 2Fh. La función 2Fh lee los sectores de la ROM en lugar del disco. Así el juego funciona sin cambios en su forma de cargar.

El entorno de Disk BASIC necesita tres zonas de RAM tomadas de un Sony HB-F900. No están sueltas en el repositorio: `fuentes/rom/saca_blobs.py` las saca del parche IPS.

## 4. La traducción

- Cada frase japonesa se cambia por un aviso `F1h nn nn FFh`. La rutina de imprimir (1E59h) manda el código F1h a un **lector propio en DC8Ch**. El lector busca la frase en la tabla del banco 51 y la lee de la ROM.
- La fuente 1 (sector 248) se cambia por una fuente latina de 8×11 puntos, la misma de Manhattan Requiem.
- El texto usa el modo estrecho del juego (5578h): 40 columnas y 5 líneas en los diálogos y 20 letras en los menús.
- La pantalla de descanso busca sus cinco rótulos contando FFh desde 86E4h. Por eso los rótulos van juntos.
- El fichero de traducción tiene una línea por frase: la posición de la frase japonesa en el disco, `|` y el texto. En el texto, `|` fuerza un salto de línea.

## 5. Listas y marcos

Las listas del original son demasiado estrechas para el castellano:

- Las columnas de las listas pasan de 146 a 150 puntos y el resalte cubre 18 letras.
- El punteado de los lados se dibuja con la rutina `LADO`, en E000h (`fuentes/rom/km_lado.asm`).
- Al volver de la 2.ª ventana de una lista, la rutina `ANCHO` (E031h, llamada desde 1474h) borra el borde que quedaba.
- Los marcos de la pantalla de descanso son 8 puntos más anchos.

`LADO` y `ANCHO` están en E000h porque el búfer de dibujos (C000h-D9FFh) pisaba la primera dirección elegida, D000h.

## 6. Reglas del juego

La tabla de reglas está en RAM 3BD2h. Cada regla es una lista de frases (banco y número) y una marca que se pone cuando han salido todas. Las respuestas vacías (códigos 01h-03h, sin texto) también cuentan. Por eso conviene hacer cada pregunta tres veces.

La comprobación de culpables está en 0556h: un byte por caso. La solución (`docs/solucion.pdf`) sigue estas reglas.

## 7. Defectos del disco original

- Los glifos つ y て de la fuente japonesa están desplazados. La traducción no los usa.
- El dibujo del jarrón y el fondo de la pantalla «END» salen con rayas verticales. Pasa igual con el disco original en openMSX. Probablemente los datos están dañados en el volcado.
