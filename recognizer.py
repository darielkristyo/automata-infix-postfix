# Recognizer Infix (DFA) and Postfix (stack-based PDA)
# Operand: one letter (a-z/A-Z) or digit (0-9)
# Operators: + - * /
# Infix grammar: operand (operator operand)*
# Postfix: operand operand operator ... (each operator combines two operands)

import re

OPERAND = re.compile(r"^[A-Za-z0-9]$")
OPERATORS = set("+-*/")

def recognize_infix(expr):
    """DFA: q0 expects operand; q1 expects operator or end; qdead invalid."""
    s = expr.replace(" ", "")
    if not s:
        return False, "Input kosong ditolak."

    state = "q0"  # expecting operand
    for ch in s:
        if state == "q0":
            if OPERAND.match(ch):
                state = "q1"
            else:
                state = "qdead"
        elif state == "q1":
            if ch in OPERATORS:
                state = "q0"
            else:
                state = "qdead"
        else:
            return False, "Ditolak: masuk state dead."

    accepted = state == "q1"
    return accepted, ("Diterima: pola operand/operator valid." if accepted
                      else "Ditolak: ekspresi berakhir saat masih menunggu operand.")

def recognize_postfix(expr):
    """PDA-style recognizer: stack/count of available operands.
    Each operand adds one item; each operator requires >=2 and reduces by one.
    """
    s = expr.replace(" ", "")
    if not s:
        return False, "Input kosong ditolak."
    available = 0
    for ch in s:
        if OPERAND.match(ch):
            available += 1
        elif ch in OPERATORS:
            if available < 2:
                return False, f"Ditolak: operator '{ch}' membutuhkan dua operand."
            available -= 1
        else:
            return False, f"Ditolak: simbol '{ch}' tidak termasuk alfabet."
    accepted = available == 1
    return accepted, ("Diterima: postfix membentuk satu hasil." if accepted
                      else "Ditolak: postfix tidak menghasilkan tepat satu nilai.")

def main():
    print("=== Recognizer Notasi Matematika ===")
    print("1. Infix")
    print("2. Postfix")
    print("3. Keluar")
    while True:
        choice = input("\nPilih menu (1/2/3): ").strip()
        if choice == "3":
            print("Selesai.")
            break
        if choice not in ("1", "2"):
            print("Pilihan tidak valid.")
            continue
        expr = input("Masukkan ekspresi: ")
        if choice == "1":
            accepted, message = recognize_infix(expr)
            notation = "Infix"
        else:
            accepted, message = recognize_postfix(expr)
            notation = "Postfix"
        print(f"{notation}: {'ACCEPT' if accepted else 'REJECT'}")
        print(message)

if __name__ == "__main__":
    main()
