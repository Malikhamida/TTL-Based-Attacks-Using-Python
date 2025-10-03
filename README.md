# Detecting and Preventing TTL-Based Attacks Using Python

## 📌 Overview
This project demonstrates how to detect and prevent **TTL (Time-To-Live) based attacks** using Python and [WinDivert](https://reqrypt.org/windivert.html).  
TTL-based attacks exploit manipulation of the IP header's TTL field to bypass security mechanisms, mislead packet routing, or disguise malicious traffic.  

By leveraging **WinDivert** (a Windows packet capture/diversion driver) and custom Python scripts, this project captures, analyzes, and filters suspicious packets to mitigate such attacks.

---

## 🚀 Features
- Capture and inspect packets at the network layer.
- Detect abnormal TTL values indicative of spoofing or tunneling.
- Block or drop malicious packets in real-time.
- Example test scripts for validating detection logic.

---

## 🗂 Project Structure
Detecting and Preventing TTL-Based Attacks Using Python/
│── active_hotspot.py # Main script for monitoring/detection
│── test.py # Testing functionality
│── WinDivert-2.2.2-A/ # WinDivert library (binaries, headers, docs)


---

## ⚙️ Requirements
- **Windows OS** (since WinDivert is Windows-only)
- Python **3.7+**
- [WinDivert 2.2.2](https://reqrypt.org/windivert.html) (included in the repo)

Python libraries:
```bash
pip install pydivert


Run the detection script:
python active_hotspot.py

To test functionality:
python test.py


📖 How It Works

Packet Capture: WinDivert intercepts packets from the Windows network stack.

TTL Analysis: The script checks if TTL values deviate from expected ranges.

Prevention: Suspicious packets are blocked/dropped before reaching applications.

📚 References

WinDivert Documentation

Pfleeger, C. P., & Pfleeger, S. L. Security in Computing (for background on network attacks)

📜 License
This project is for educational and research purposes only.
Refer to the included WinDivert license for usage restrictions.
