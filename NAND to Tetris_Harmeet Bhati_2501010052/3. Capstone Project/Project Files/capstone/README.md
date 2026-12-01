# K.R. Mangalam University — Nand2Tetris Capstone

K = 17

## Required tools
Use the Hardware Simulator from `../tools/HardwareSimulator.bat` for the HDL chips.
Use the CPU Emulator from `../tools/CPUEmulator.bat` for `Box.hack`.

## Files
- CPU.hdl — CPU implementation
- Memory.hdl — RAM/Screen/Keyboard routing
- Computer.hdl — complete Hack computer
- assembler.py — two-pass assembler with duplicate-label warning
- Box.asm / Box.hack — keyboard-controlled 32×20 pixel box
- Add.asm, Max.asm, Rect.asm, Pong.asm — assembler workloads

For K=17: K mod 3 = 2, so duplicate labels must produce a warning. K mod 4 = 1, so the box is 32 pixels wide.
