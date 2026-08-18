# 🛡️ IP Port Scan Detector

A Python-based educational project that simulates the detection of suspicious connection patterns and possible port scanning activity.

## 📌 About

This project simulates a basic security monitoring system that analyzes connection attempts from IP addresses.

The system records the ports accessed by each IP address and generates an alert when an IP attempts to connect to multiple different ports.

## ⚙️ How It Works

The system:

1. Receives an IP address and port.
2. Records the connection attempt.
3. Tracks different ports accessed by each IP.
4. Compares the number of unique ports with a predefined limit.
5. Generates an alert when the limit is reached.

## 🛠️ Technologies

* Python
* Google Colab

## 🚨 Example

If an IP address attempts to access four or more different ports, the system generates an alert:

```text
[LOG] 192.168.1.10 attempted connection to port 80
[LOG] 192.168.1.10 attempted connection to port 443
[LOG] 192.168.1.10 attempted connection to port 22
[LOG] 192.168.1.10 attempted connection to port 21

[ALERT] Possible port scan detected!
[ALERT] Suspicious IP: 192.168.1.10
```

## 📚 Concepts Practiced

* Functions
* Dictionaries
* Lists
* Sets
* Loops
* Conditional statements
* Data validation
* Basic security monitoring logic

## ⚠️ Disclaimer

This project is an educational simulation. It does not monitor real network traffic or perform real port scanning detection.

## 🚀 Project Status

Completed as an introductory cybersecurity project, with possibilities for future improvements such as log files, real network data, and a graphical interface.
