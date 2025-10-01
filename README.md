# 🧭 TCP Socket Messaging System

A simple yet extensible **TCP client–server messaging system** built using Python's `socket` and `threading` libraries.  
This project demonstrates how to build a scalable, low-level communication layer between clients and a server — with support for **storing, retrieving, and broadcasting messages**.

---

## 🚀 Features

- 🧑‍💻 **Client–Server Communication** using TCP sockets  
- 📬 **Send and retrieve messages** from the server  
- 📝 **Indexed message retrieval** — fetch any message by offset  
- 🌐 **Multi-client handling** using Python `threading`  
- 📊 **Global message store** maintained on the server  
- 🧠 Clean and modular code, easy to extend for new use cases

---

## 🧰 Tech Stack

- **Language:** Python 3  
- **Networking:** TCP Sockets (`socket` module)  
- **Concurrency:** Python `threading`  
- **Planned Integration:** Apache Kafka for scalable pub-sub messaging (future enhancement 🚀)

---

## 📂 Project Structure
tcp-socket-app/
│
├── client.py # Client application to send & retrieve messages
├── server.py # Multi-threaded server handling clients & storing messages
└── README.md # Project documentation


---

## 🖥️ How It Works

1. **Start the Server**  
   ```bash
   python3 server.py


Run the Client (in a separate terminal or machine)

python3 client.py

Choose an Option
- A → Send a new message
- B → Retrieve all messages
- C → Retrieve message by index
- D → Disconnect
