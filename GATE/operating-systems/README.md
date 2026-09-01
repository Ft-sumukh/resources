# 💻 Operating Systems for GATE CSE

> **Operating Systems is high-yield for both GATE and Technical Interviews at systems companies (NVIDIA, Microsoft, Apple).**

---

## 📖 Standard Textbooks & Reference
- **Operating System Concepts (10th Edition)** - Silberschatz, Galvin, Gagne
- **Operating Systems: Three Easy Pieces (OSTEP)** - Remzi H. Arpaci-Dusseau & Andrea C. Arpaci-Dusseau

---

## 🎯 Core GATE Syllabus Breakdown
1. **Processes & Threads**: Process Control Block (PCB), Forking, Context switching overhead, User vs Kernel threads.
2. **CPU Scheduling**: FCFS, SJF, SRTF, Round Robin (Time quantum effect), Priority scheduling, Multilevel Feedback Queue.
3. **Process Synchronization**: Race conditions, Critical Section requirements (Mutual Exclusion, Progress, Bounded Waiting), Peterson's Algorithm, Semaphores (Counting & Binary), Classical IPC problems (Producer-Consumer, Readers-Writers, Dining Philosophers).
4. **Deadlocks**: 4 Necessary conditions (Mutual Exclusion, Hold & Wait, No Preemption, Circular Wait), Resource Allocation Graph (RAG), Banker's Safety Algorithm, Deadlock Recovery.
5. **Memory Management**: Logical vs Physical address, Paging, Multilevel Paging address translation, Inverted page table, TLB Hit ratio & Effective Memory Access Time (EMAT):
   $$	ext{EMAT} = h(t_{	ext{TLB}} + m) + (1-h)(t_{	ext{TLB}} + 2m)$$
6. **Virtual Memory**: Page fault handling, Page replacement algorithms (FIFO, Belady's Anomaly, LRU, Optimal).
7. **File Systems & Disk Scheduling**: Inode structures, Disk access time = Seek time + Rotational latency + Transfer time. FCFS, SSTF, SCAN, C-SCAN, LOOK, C-LOOK.

---

## 🔗 Practice & PYQs
- **[GateOverflow Operating Systems PYQs](https://gateoverflow.in/questions/operating-systems)** | Last Verified: `2026-09-01`
