# Caesar Cipher CLI Tool

A professional command-line Caesar Cipher implementation built with Python as part of my cybersecurity internship tasks at CovalentX.

## Features

- Message Encryption
- Message Decryption
- Brute Force Attack Mode
- Supports:
  - Uppercase letters
  - Lowercase letters
  - Numbers
  - Symbols
  - Printable characters
- Input validation
- CLI-based interaction

## Technologies Used

- Python 3
- Git
- GitHub

## Project Structure

```bash
caesar-cipher-tool/
│
├── src/
│   └── cipher.py
│
├── screenshots/
├── docs/
├── README.md
├── requirements.txt
```

## How It Works

The Caesar Cipher shifts characters using modular arithmetic.

Encryption formula:

```
E(x) = (x + n) mod len(symbols)
```

Decryption formula:

```
D(x) = (x - n) mod len(symbols)
```

Where:
- `x` = character index
- `n` = shift key

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_LINK
```

Navigate into the project:

```bash
cd caesar-cipher-tool
```

Run the program:

```bash
python src/cipher.py
```

## Example

### Encryption

Input:
```text
Hello World!
```

Shift:
```text
3
```

Output:
```text
Khoor#Zruog$
```

## Educational Purpose

This project was created for educational and cybersecurity learning purposes only.

## Future Improvements

- GUI version
- File encryption support
- Save encrypted output
- Custom symbol sets
- Password-protected encryption

## Author

Ahmed Abubakar
