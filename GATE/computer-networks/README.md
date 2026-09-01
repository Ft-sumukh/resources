# 🌐 Computer Networks for GATE CSE

> **Computer Networks tests protocol mechanics, sliding window calculations, IP subnetting, and routing algorithms.**

---

## 📖 Standard Textbooks & Reference
- **Computer Networking: A Top-Down Approach (8th Edition)** - James F. Kurose & Keith W. Ross
- **Data Communications and Networking** - Behrouz A. Forouzan
- **Computer Networks** - Andrew S. Tanenbaum

---

## 🎯 High-Yield Formulas & Topics
1. **Flow & Error Control (Sliding Window Protocols)**:
   - Propagation Delay $T_p = rac{	ext{Distance}}{	ext{Speed}}$, Transmission Delay $T_t = rac{	ext{Data Size}}{	ext{Bandwidth}}$.
   - $a = rac{T_p}{T_t}$.
   - **Stop-and-Wait Efficiency**: $\eta = rac{1}{1 + 2a}$.
   - **Go-Back-N (GBN)**: Sender window size $W_s = 2^k - 1$ or $1 + 2a$, Receiver window $W_r = 1$. $\eta = rac{W_s}{1 + 2a}$.
   - **Selective Repeat (SR)**: $W_s = 2^{k-1}$, $W_r = 2^{k-1}$.
2. **MAC Protocols**: Pure ALOHA ($\eta_{\max} = 18.4\%$), Slotted ALOHA ($\eta_{\max} = 36.8\%$), CSMA/CD minimum frame size: $L \ge 2 	imes T_p 	imes 	ext{Bandwidth}$.
3. **Network Layer & IP Addressing**:
   - IPv4 header fields (Total length, IHL, TTL, Identification, Flags, Fragment offset).
   - CIDR Classless Subnetting: Subnet mask, network ID, broadcast address, valid host range.
   - Routing: Distance Vector Routing (Count to Infinity problem), Link State Routing (Dijkstra).
4. **Transport Layer**: TCP 3-way handshake, TCP congestion control (Slow start, Congestion avoidance, Fast retransmit, Fast recovery), TCP header flags.
5. **Application Layer**: DNS hierarchy, HTTP persistent vs non-persistent connections, SMTP, POP3, IMAP.

---

## 🔗 Practice & PYQs
- **[GateOverflow Computer Networks PYQs](https://gateoverflow.in/questions/computer-networks)** | Last Verified: `2026-09-01`
