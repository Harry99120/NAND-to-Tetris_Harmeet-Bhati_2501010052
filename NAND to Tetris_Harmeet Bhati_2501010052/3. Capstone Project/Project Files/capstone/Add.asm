// Add two RAM values: R0 + R1 -> R2
@R0
D=M
@R1
D=D+M
@R2
M=D
(END)
@END
0;JMP
