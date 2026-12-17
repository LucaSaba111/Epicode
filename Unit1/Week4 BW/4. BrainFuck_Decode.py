"""Interprete Brainfuck usato nella Build Week 1 (Theta) per decodificare
il messaggio nascosto trovato durante l'analisi del codice malevolo.

Uso:
    python "4. BrainFuck_Decode.py" [FILE]
    (senza FILE il codice viene chiesto in modo interattivo)
"""
import argparse

TAPE_SIZE = 30000


def match_brackets(code):
    """Precalcola le coppie [ ] e segnala parentesi non bilanciate."""
    pairs, stack = {}, []
    for i, c in enumerate(code):
        if c == '[':
            stack.append(i)
        elif c == ']':
            if not stack:
                raise ValueError(f"']' senza '[' corrispondente alla posizione {i}")
            j = stack.pop()
            pairs[i], pairs[j] = j, i
    if stack:
        raise ValueError(f"'[' senza ']' corrispondente alla posizione {stack[-1]}")
    return pairs


def brainfuck_interpreter(code):
    tape = [0] * TAPE_SIZE  # Inizializziamo un nastro con 30.000 celle
    pointer = 0             # Puntatore inizializzato alla prima cella
    output = []             # Lista per raccogliere l'output
    pairs = match_brackets(code)
    i = 0                   # Indice dell'istruzione corrente

    while i < len(code):
        command = code[i]

        if command == '>':
            pointer = (pointer + 1) % TAPE_SIZE
        elif command == '<':
            pointer = (pointer - 1) % TAPE_SIZE
        elif command == '+':
            tape[pointer] = (tape[pointer] + 1) % 256  # celle a 8 bit, come da specifica
        elif command == '-':
            tape[pointer] = (tape[pointer] - 1) % 256
        elif command == '.':
            output.append(chr(tape[pointer]))  # Aggiunge il carattere ASCII all'output
        elif command == ',':
            # Non gestiamo l'input in questo caso
            pass
        elif command == '[' and tape[pointer] == 0:
            i = pairs[i]  # Salta alla fine del loop
        elif command == ']' and tape[pointer] != 0:
            i = pairs[i]  # Torna all'inizio del loop

        i += 1

    return ''.join(output)


def main():
    parser = argparse.ArgumentParser(description="Decodifica un programma Brainfuck.")
    parser.add_argument("file", nargs="?", help="file contenente il codice Brainfuck")
    args = parser.parse_args()

    if args.file:
        with open(args.file, encoding="utf-8") as f:
            brainfuck_code = f.read()
    else:
        brainfuck_code = input("Inserisci il codice che vuoi decriptare:\n")

    try:
        result = brainfuck_interpreter(brainfuck_code)
    except ValueError as e:
        print(f"Codice non valido: {e}")
        return
    print("Output decifrato:", result)


if __name__ == "__main__":
    main()
