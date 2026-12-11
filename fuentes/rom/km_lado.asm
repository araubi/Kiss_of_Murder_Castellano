; Lados punteados del recuadro de listas (sustituye a la rutina 14D6h del juego; en Manhattan Requiem, 1371h).
; El dibujo del punteado se ha movido a la página 1, x=C0h, y=56h-75h (32 filas),
; porque al ensanchar las listas su sitio original pisaba el logotipo.
; Entrada: HL = destino (L = x/2, H = y), D = alto, E = ancho.
; araubi con Claude, 8-11-2026 (igual que en Manhattan Requiem v3). CC BY-NC-SA 4.0.
COPIA_R32	equ	158Fh		; del juego: R32-R39 (origen DE, destino HL), C = puerto, B = 0
LADO		equ	0E000h
	org	LADO
	push	hl
	push	de
l_buc:	ld	a,d
	cp	33
	jr	c,l_1
	ld	a,32		; trozos de 32 filas (par: el punteado repite cada 2)
l_1:	push	hl
	push	de
	push	af
	ld	de,5660h	; origen: y = 56h, x = 60h*2
	call	COPIA_R32
	pop	af
	pop	de
	out	(c),e		; NX
	out	(c),b
	out	(c),a		; NY
	out	(c),b
	out	(c),b
	out	(c),b
	ld	b,0D0h		; HMMM
	out	(c),b
	ei
	pop	hl
	ld	b,a
	add	a,h
	ld	h,a
	ld	a,d
	sub	b
	ld	d,a
	jr	nz,l_buc
	pop	de
	pop	hl
	ret

; Ancho del fondo que repone la rutina 1471h al cambiar de ventana en las listas
; (el juego hacía NX = 2L+2 con el ancho antiguo y dejaba a la derecha el borde de
; la segunda ventana). Ahora NX = 2L+6. Llamada desde 1474h (antes CB 15 2C 2C).
ANCHO:	rl	l
	ld	a,l
	add	a,6
	ld	l,a
	ret
