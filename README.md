# Recognizer Infix dan Postfix

Program Python untuk mengenali:
- Infix menggunakan DFA dengan pola operand/operator bergantian.
- Postfix menggunakan penghitungan operand (model PDA/stack konseptual).

## Alfabet
Operand: satu huruf atau angka (a-z, A-Z, 0-9)
Operator: + - * /

## Aturan
Infix: operand (operator operand)*, contoh `a+b`, `a+b*c` (tanpa precedence parsing).
Postfix: operand operand operator, dan kombinasi valid yang akhirnya menyisakan tepat satu nilai, contoh `ab+`, `abc*+`.

## Menjalankan
```bash
python recognizer.py
```
