// Capstone Box program - K = 17
// 17th screen row, 20 rows high, 32 pixels wide.
// Two consecutive 16-pixel words are written for each row.

(LOOP_START)
    // KBD is non-zero while a key is being held.
    @KBD
    D=M
    @FILL_ON
    D;JNE

    // Released: use zero to erase the rectangle.
    @R15
    M=0
    @PAINT
    0;JMP

(FILL_ON)
    // Key pressed: use -1 to fill the rectangle.
    @R15
    M=-1

(PAINT)
    // SCREEN + (17 * 32) = 16928.
    @SCREEN
    D=A
    @544
    D=D+A
    @R13
    M=D

    // 20 rows.
    @20
    D=A
    @R14
    M=D

(ROW)
    // Write word 0.
    @R15
    D=M
    @R13
    A=M
    M=D

    // Move one word right.
    @R13
    M=M+1

    // Write word 1.
    @R15
    D=M
    @R13
    A=M
    M=D

    // The pointer currently addresses the second word.
    // Add 31 so the next iteration begins 32 words later.
    @R13
    D=M
    @31
    D=D+A
    @R13
    M=D

    // Decrease row counter.
    @R14
    M=M-1
    D=M
    @ROW
    D;JGT

    @LOOP_START
    0;JMP
