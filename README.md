# Caesar Cipher Encryption & Decryption Tool

Professional Python Tkinter desktop application for encrypting and decrypting text using the Caesar Cipher algorithm.

## Project Title

**Project 2 - Basic Encryption & Decryption**  
**DecodeLabs Cyber Security Internship 2026**

## Overview

This project demonstrates a classic substitution cipher with a clean graphical user interface built in Tkinter. Users can enter text, provide a shift key, and instantly encrypt or decrypt messages while preserving spaces, numbers, and punctuation.

The application is designed to be simple enough for academic submission and polished enough for a GitHub portfolio.

## Features

- Clean, professional Tkinter GUI
- Encrypt text using the Caesar Cipher algorithm
- Decrypt text using the same shift key
- Supports uppercase and lowercase letters
- Preserves spaces, digits, and punctuation
- Displays original, encrypted, and decrypted text
- Copy result to clipboard
- Clear all fields with one click
- Input validation with status messages
- Well-commented Python code for easy understanding

## How It Works

The Caesar Cipher shifts alphabetic characters by a fixed number of positions in the alphabet.

- `ord()` converts a character into its ASCII/Unicode value
- `chr()` converts the shifted numeric value back into a character
- `% 26` wraps the shift around the alphabet

Example:

- Plaintext: `Hello World!`
- Shift Key: `3`
- Encrypted: `Khoor Zruog!`
- Decrypted: `Hello World!`

## Project Structure

```text
Caesar Cipher Encryption & Decryption Tool/
+-- main.py
+-- README.md
`-- .gitignore
```

## Requirements

- Python 3.x
- Tkinter

Tkinter is included with most standard Python installations.

## Run the Application

```bash
python main.py
```

## Core Functions

The application uses the required functions:

- `encrypt_text()`
- `decrypt_text()`
- `clear_fields()`

## Educational Value

This project helps demonstrate:

- Basic cryptography concepts
- String manipulation in Python
- ASCII character shifting
- Use of `ord()`, `chr()`, and modulo arithmetic
- Desktop GUI development with Tkinter
- Input validation and user-friendly application design

## Portfolio Notes

This repository is suitable for showcasing:

- Python fundamentals
- GUI application development
- Cybersecurity internship project work
- Clean code structure and documentation

To strengthen the GitHub presentation further, consider adding:

- Application screenshots
- A short demo GIF
- GitHub topics such as `python`, `tkinter`, `caesar-cipher`, `cybersecurity`, and `desktop-app`

## License

This project may be used for educational and portfolio purposes.
