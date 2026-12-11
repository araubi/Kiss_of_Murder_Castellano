#!/bin/bash
# Genera la MegaROM en castellano de Kiss of Murder a partir del disco japonés.
# Necesita pasmo y python3 (con Pillow).
# Uso: fuentes/hazlo.sh kiss_of_murder.dsk KissOfMurder_ES.rom
# araubi con Claude, 2026. MIT.
set -e
D=$(realpath "$1"); S=$(realpath -m "$2")
cd "$(dirname "$0")"
PASMO=${PASMO:-pasmo}
(cd rom && python3 saca_blobs.py ../../parche/KissOfMurder_ES.ips \
  && $PASMO km_pagina3_es.asm km_pagina3_es.bin km_pagina3_es.sym && $PASMO km_paso.asm km_paso.bin \
  && $PASMO km_lado.asm km_lado.bin && $PASMO km_megarom_es.asm b0_es.bin b0_es.sym)
cat es/trad/k*.txt > es/traduccion.txt
python3 es/build_es.py "$D" es/traduccion.txt rom/b0_es.bin rom/km_pagina3_es.sym "$S"
sha1sum "$S"
