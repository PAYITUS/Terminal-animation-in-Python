# 🎬 Terminal Animation in Python

An interactive **ASCII animation player** for the terminal, compatible with both **Linux (Bash)** and **Windows (CMD)**.

![License: GPL v3](https://shields.io)
![Python](https://shields.io)
![Platform](https://shields.io)

---

## 📋 Overview & Compatibility

* **Cross-platform:** Runs smoothly on both `bash` and `cmd`.
* **Windows:** Fully compatible with **Windows 10** and **Windows 11** *(may experience issues on Windows 7)*.
* **Linux:** Works across all distributions (Debian, Ubuntu, Arch, etc.).
  * *Note:* Requires `curl` to stream the animations. If you don't have it installed, run:
    ```bash
    # Debian / Ubuntu
    sudo apt install curl

    # Arch Linux
    sudo pacman -S curl
    # Fedora
    sudo dnf install curl
    ```
    
---

## 🚀 Installation & Running

1. **Clone the repository:**
   ```bash
   git clone https://github.com/PAYITUS/Terminal-animation-in-Python.git
   cd Terminal-animation-in-Python
   ```

2. **Run the player:**
   ```bash
   python3 animator.py
   ```
   *(On Windows, use `python animator.py`)*

---


## 🎮 How to Use

* **Navigation:** Select your desired animation using the **number keys** on your keyboard or keypad.
* **Connection:** An **active internet connection** is required to fetch and play the ASCII streams.
* **close the animation** To close the animation, just press **Ctrl + C**
---

## 📜 License

This project is licensed under the **GNU General Public License v3.0** — see the [LICENSE](LICENSE) file for details.
