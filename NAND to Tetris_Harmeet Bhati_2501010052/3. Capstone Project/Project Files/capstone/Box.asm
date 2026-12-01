// K = 52
// Box: row 52, height 20 rows, width 16 pixels (1 screen word)
// While any key is pressed: black box appears.
// When the key is released: box disappears.

(LOOP)
@KBD
D=M
@DRAW
D;JNE
@CLEAR
0;JMP

(DRAW)
@18048
D=A
@R13
M=D
@20
D=A
@R14
M=D

(DRAW_LOOP)
@R13
A=M
M=-1

@R13
D=M
@32
D=D+A
@R13
M=D

@R14
M=M-1
D=M
@DRAW_LOOP
D;JGT
@LOOP
0;JMP

(CLEAR)
@18048
D=A
@R13
M=D
@20
D=A
@R14
M=D

(CLEAR_LOOP)
@R13
A=M
M=0

@R13
D=M
@32
D=D+A
@R13
M=D

@R14
M=M-1
D=M
@CLEAR_LOOP
D;JGT
@LOOP
0;JMP
