// K = 52
// Modified position:
// Row = 12
// Column = 4th screen word
// Width = 16 pixels
// Height = 20 rows
//
// While any key is pressed: black box appears.
// When the key is released: box disappears.

(LOOP)
@KBD
D=M
@DRAW
D;JNE

@CLEAR
0;JMP


// =========================
// DRAW BLACK BOX
// =========================

(DRAW)

// SCREEN = 16384
// Row 12 = 32 * 12 = 384
// 4th word = offset 3
// Address = 16384 + 384 + 3 = 16771

@16562
D=A
@R13
M=D

// Height = 20 rows
@20
D=A
@R14
M=D


(DRAW_LOOP)

// Go to current screen word
@R13
A=M

// Make all 16 pixels black
M=-1

// Move to same column in next row
@32
D=A
@R13
M=D+M

// Decrease row counter
@R14
M=M-1
D=M

@DRAW_LOOP
D;JGT

@LOOP
0;JMP


// =========================
// CLEAR BLACK BOX
// =========================

(CLEAR)

// Same starting address: 16771
@16562
D=A
@R13
M=D

// Height = 20 rows
@20
D=A
@R14
M=D


(CLEAR_LOOP)

// Clear current screen word
@R13
A=M
M=0

// Move to same column in next row
@32
D=A
@R13
M=D+M

// Decrease row counter
@R14
M=M-1
D=M

@CLEAR_LOOP
D;JGT

@LOOP
0;JMP