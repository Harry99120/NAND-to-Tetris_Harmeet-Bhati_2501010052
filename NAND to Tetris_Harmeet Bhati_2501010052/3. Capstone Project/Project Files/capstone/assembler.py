"""Two-pass assembler for the Hack capstone.

The implementation is intentionally written independently from the standard
assembler style used in the lab examples.  K = 17, so K % 3 == 2 and duplicate
labels produce a warning instead of silently replacing the first address.
"""
from pathlib import Path
import re
import sys

BASE_SYMBOLS = {
    **{f"R{i}": i for i in range(16)},
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576,
}
DEST_BITS = dict(zip(("", "M", "D", "MD", "A", "AM", "AD", "AMD"),
                     ("000", "001", "010", "011", "100", "101", "110", "111")))
JUMP_BITS = dict(zip(("", "JGT", "JEQ", "JGE", "JLT", "JNE", "JLE", "JMP"),
                     ("000", "001", "010", "011", "100", "101", "110", "111")))
COMP_BITS = {
    "0":"0101010", "1":"0111111", "-1":"0111010", "D":"0001100", "A":"0110000",
    "!D":"0001101", "!A":"0110001", "-D":"0001111", "-A":"0110011", "D+1":"0011111",
    "A+1":"0110111", "D-1":"0001110", "A-1":"0110010", "D+A":"0000010", "D-A":"0010011",
    "A-D":"0000111", "D&A":"0000000", "D|A":"0010101", "M":"1110000", "!M":"1110001",
    "-M":"1110011", "M+1":"1110111", "M-1":"1110010", "D+M":"1000010", "D-M":"1010011",
    "M-D":"1000111", "D&M":"1000000", "D|M":"1010101",
}
SYMBOL = re.compile(r"[A-Za-z_.$:][A-Za-z0-9_.$:]*\Z")

def normalise(text):
    cleaned=[]
    for number, raw in enumerate(text.splitlines(), 1):
        raw=raw.split('//',1)[0]
        cleaned.append((number, ''.join(raw.split())))
    return cleaned

def problem(line, msg):
    raise ValueError(f"line {line}: {msg}")

def first_pass(lines):
    table=dict(BASE_SYMBOLS)
    labels={}
    rom=0
    for number, text in lines:
        if not text:
            continue
        if text.startswith('('):
            if not text.endswith(')'):
                problem(number, 'unterminated label')
            name=text[1:-1]
            if not SYMBOL.fullmatch(name):
                problem(number, 'invalid label')
            if name in table:
                print(f"Warning: duplicate label '{name}' on line {number}; original address retained.")
                continue
            table[name]=rom
            labels[name]=rom
        else:
            rom+=1
    return table, labels

def c_instruction(text, number):
    left,right=(text.split('=',1) if '=' in text else ('',text))
    if left.count('=') or right.count('='):
        problem(number,'too many = symbols')
    if ';' in right:
        comp,jump=right.split(';',1)
    else:
        comp,jump=right,''
    if ';' in jump:
        problem(number,'too many ; symbols')
    if left not in DEST_BITS:
        problem(number,f"unknown destination '{left}'")
    if comp not in COMP_BITS:
        problem(number,f"unknown computation '{comp}'")
    if jump not in JUMP_BITS:
        problem(number,f"unknown jump '{jump}'")
    return '111'+COMP_BITS[comp]+DEST_BITS[left]+JUMP_BITS[jump]

def second_pass(lines, table):
    result=[]
    variables={}
    next_free=16
    for number,text in lines:
        if not text or text.startswith('('):
            continue
        if text.startswith('@'):
            key=text[1:]
            if not key:
                problem(number,'empty A-instruction')
            if key.isdecimal():
                value=int(key)
                if value>32767:
                    problem(number,'address is larger than 32767')
            else:
                if not SYMBOL.fullmatch(key):
                    problem(number,f"invalid symbol '{key}'")
                if key not in table:
                    table[key]=next_free
                    variables[key]=next_free
                    next_free+=1
                value=table[key]
            result.append(format(value,'016b'))
        else:
            result.append(c_instruction(text,number))
    return result,variables

def assemble(path):
    path=Path(path)
    if not path.is_file():
        print(f"Error: {path} does not exist")
        return 2
    lines=normalise(path.read_text(encoding='utf-8'))
    table,labels=first_pass(lines)
    code,variables=second_pass(lines,table)
    target=path.with_suffix('.hack')
    target.write_text('\n'.join(code)+'\n',encoding='utf-8')
    with (path.parent/'symbols.txt').open('w',encoding='utf-8') as out:
        out.write('SYMBOL\tADDRESS\tTYPE\n')
        for name,address in labels.items(): out.write(f'{name}\t{address}\tLABEL\n')
        for name,address in variables.items(): out.write(f'{name}\t{address}\tVARIABLE\n')
    print(f"Assembled {path.name}: {len(code)} instructions -> {target.name}")
    return 0

def main():
    if len(sys.argv)!=2:
        print('Usage: python assembler.py <file.asm>')
        return 2
    try:
        return assemble(sys.argv[1])
    except ValueError as exc:
        print('Assembly failed:',exc)
        return 1

if __name__=='__main__':
    raise SystemExit(main())
