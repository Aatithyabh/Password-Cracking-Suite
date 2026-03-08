<p align="center">
  <h1 align="center">🔓 Password Cracking Suite</h1>
  <p align="center">
    <strong>A multi-threaded, offline password hash cracker for educational & authorized security auditing.</strong>
  </p>
  <p align="center">
    <img src="https://img.shields.io/badge/python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.8+"/>
    <img src="https://img.shields.io/badge/license-MIT-green?style=for-the-badge" alt="MIT License"/>
    <img src="https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey?style=for-the-badge" alt="Platform"/>
  </p>
</p>

---

> **⚠️ DISCLAIMER**
> This tool is intended **solely for educational purposes and authorized security auditing**.
> Unauthorized use of this tool against systems you do not own or have explicit permission to test is **illegal and unethical**.
> The author assumes no liability for misuse.

---

## ✨ Features

- **Dictionary Attack** — Crack hashes using wordlist files
- **Multi-threaded** — Leverages all CPU cores via `ProcessPoolExecutor` for maximum speed
- **Hash Generation** — Generate hashes from plaintext for testing
- **Auto-Detection** — Automatically identifies hash type (MD5, SHA-1, SHA-256, bcrypt)
- **Batch Processing** — Streams large wordlists in configurable batches (default: 10,000)
- **bcrypt Support** — Full support for bcrypt salted hashes

## 🧩 Supported Algorithms

| Algorithm | Hash Length | Salted | Speed    |
|-----------|-----------|--------|----------|
| MD5       | 32 chars  | ❌      | ⚡ Fast   |
| SHA-1     | 40 chars  | ❌      | ⚡ Fast   |
| SHA-256   | 64 chars  | ❌      | ⚡ Fast   |
| bcrypt    | 60 chars  | ✅      | 🐢 Slow  |

## 📁 Project Structure

```
Password Cracking Suite/
├── main.py                          # CLI entry point
├── cracker/
│   ├── __init__.py
│   ├── dictionary_attack.py         # Multi-threaded dictionary attack engine
│   └── hash_utils.py                # Hash generation & type detection
├── wordlists/
│   └── rockyou.txt                  # Sample wordlist (57 entries)
├── requirements.txt
├── LICENSE
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Python **3.8+**
- pip

### Installation

```bash
# Clone the repository
git clone https://github.com/<your-username>/password-cracking-suite.git
cd password-cracking-suite

# (Optional) Create a virtual environment
python -m venv venv
source venv/bin/activate        # Linux/macOS
venv\Scripts\activate           # Windows

# Install dependencies
pip install -r requirements.txt
```

## 📖 Usage

### Generate a Hash

```bash
# SHA-256 (default)
python main.py --make-hash --password secret123

# Specify algorithm
python main.py --make-hash --password secret123 --algo md5
python main.py --make-hash --password secret123 --algo bcrypt
```

### Crack a Hash

```bash
# Auto-detect algorithm
python main.py --hash 049d5133a177a55e33be1171a92276fa13a7f3f8f0a7d7adfc658b3ae2847275 \
               --wordlist wordlists/rockyou.txt

# Specify algorithm manually
python main.py --hash 049d5133a177a55e33be1171a92276fa13a7f3f8f0a7d7adfc658b3ae2847275 \
               --algo sha256 \
               --wordlist wordlists/rockyou.txt

# Crack a bcrypt hash
python main.py --hash '$2b$12$...' --wordlist wordlists/rockyou.txt
```

### Show Help

```bash
python main.py --help
```

### Example Output

```
[*] Auto-detected hash type: sha256
[*] Starting dictionary attack...
[*] Wordlist: wordlists/rockyou.txt
[*] Algorithm: sha256
[*] Using 8 CPU cores
[*] Streaming wordlist in batches of 10000

[+] Password cracked: secret123
[*] Total attempts: 36
[*] Time taken: 0.15 seconds
[*] Hashes per second: 240.00
```

## ⚙️ How It Works

1. **Hash Generation** — The target password is hashed using the specified (or auto-detected) algorithm.
2. **Batch Streaming** — The wordlist file is streamed line-by-line and split into batches of 10,000 words.
3. **Parallel Processing** — Each batch is dispatched to a separate CPU core using Python's `ProcessPoolExecutor`.
4. **Comparison** — Every candidate word is hashed and compared against the target hash.
5. **Early Exit** — As soon as a match is found, all remaining tasks are cancelled and the result is returned.

## 🤝 Contributing

Contributions are welcome! Feel free to:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<p align="center">
  <sub>Built for learning. Use responsibly. 🛡️</sub>
</p>
