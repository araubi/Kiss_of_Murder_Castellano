BIOS_ENASLT	equ	0024h
HANDLER		equ	0DC20h	; código propio en página 3 (DC20h-DD47h, antes datos del Disk BASIC)
BDOS		equ	HANDLER
TEMP		equ	0C000h
RBANK		equ	0DD48h	; lector de texto en ROM: banco actual
RPTR		equ	0DD49h	; y puntero (4000h-7FFFh)
DTA		equ	0DD4Ch
ROMSLT		equ	0DD4Eh
RAMSLT		equ	0DD4Fh
TBANK		equ	51	; banco de la tabla de frases (3 bytes por frase: banco, dirección)
; rutinas y variables de Kiss of Murder
G_BUCLE		equ	1E65h	; bucle de IMPRIME_CADENA
G_KANJI		equ	1EC5h	; dibujo de kanji tras F8h-FCh
G_DIBUJA	equ	2203h	; DIBUJA_CARACTER
G_CURSOR	equ	5531h	; principio de la línea en VRAM
G_CURSOR2	equ	552Fh	; posición actual en VRAM
G_MODO		equ	5578h	; 1 = letra estrecha (media anchura para los códigos < CDh)
