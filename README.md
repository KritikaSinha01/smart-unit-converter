# 🧠 Smart Unit Converter (CLI) – Python Project

A clean, modular command-line tool to convert between **temperature**, **distance**, and **weight** — now upgraded with a basic AI-style **smart input parser** that understands natural language queries like:


The app understands the sentence, extracts the value and units, and performs the correct conversion.

---

## ✅ Features

- Simple menu interface (`main()` loop)
- Modular code using functions
- Smart parser to understand free-form text
- Alias support (`kg`, `lbs`, `deg`, `ft`, etc.)
- Graceful error handling
- Easy to extend in the future (ML or Web app)

---

## 🧠 How Smart Mode Works

The app:
- Scans your input for **keywords** (like "temperature", "pounds", "distance")
- Uses an **alias map** to convert short forms (like `kg` → `kilograms`)
- Extracts the number and unit pair from text
- Chooses the correct handler (`temperature`, `distance`, or `weight`)
- Displays the result

No need to follow a strict format — just say it like you would in real life!

---

## 🛠 How to Run It

```bash
python3 unit_converter.py
