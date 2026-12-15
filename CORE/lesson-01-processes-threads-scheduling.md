# CORE Lesson 1: Process Management, Threads & CPU Scheduling

**Status:** Active | **Focus:** Processes vs. Threads, Context Switching, `fork()`/`exec()`, CPU Scheduling

---

## 1. Process vs. Thread (What Is Shared vs. Isolated)

| Resource | Process | Thread (within same process) |
| :--- | :--- | :--- |
| **Virtual Address Space** | Isolated (own page tables) | **Shared** (heap, globals, code) |
| **Stack & Registers** | Private | **Private** per thread (`SP`, `PC`, registers) |
| **File Descriptors** | Private table (copied on `fork`) | **Shared** |
| **Creation / Switch Cost** | Heavy (TLB flush, page table switch) | Light (same page table, no TLB flush) |
| **Failure Isolation** | Crash doesn't kill other processes | Unhandled segfault kills entire process |

### Process Control Block (PCB) & Process States
- **PCB stores:** PID, process state, program counter (`PC`), CPU registers, page table pointer (`CR3` on x86), open FD table, scheduling priority/accounting.
- **States:** `New` $\to$ `Ready` $\to$ `Running` $\to$ `Blocked/Waiting` $\to$ `Terminated`.
- **Context Switch Cost:**
  - *Direct:* Saving/restoring registers and kernel stack switch.
  - *Indirect (often larger):* Cold CPU L1/L2 caches, branch predictor pollution, and **TLB shootdowns/flushes** (mitigated by PCID/ASID tags).

---

## 2. User-Level vs. Kernel-Level Threads & `fork()` Mechanics

- **1:1 (Kernel Threads — Linux `pthreads` / NPTL):** OS schedules each thread across multiple CPU cores; blocking syscall only blocks that thread. Higher syscall overhead for creation/sync.
- **N:1 (Green Threads / Pure User-Space):** Fast user-space switching, zero kernel visibility — one blocking I/O call stalls the entire process, and cannot utilize multiple cores.
- **M:N (Hybrid — Go Goroutines):** User-space scheduler multiplexes thousands of lightweight goroutines (~2 KB initial stack) onto $M$ OS kernel threads, handing off blocked OS threads seamlessly.

### `fork()` & Copy-on-Write (CoW)
`fork()` duplicates the parent process without immediately copying physical memory pages: both parent and child share physical frames marked **read-only**. Only when either writes does the MMU trigger a page fault and the kernel copies that specific 4 KB page.

```c
// Classic interview trace: how many "hello" lines?
fork();
fork();
printf("hello\n"); // 4 processes (2^2) — beware buffered stdout without '\n' or fflush!
```

---

## 3. CPU Scheduling Algorithms & Trade-offs

| Algorithm | Preemptive? | Starvation? | Key Strength & Weakness |
| :--- | :---: | :---: | :--- |
| **FCFS** | No | No | Simple, suffers **convoy effect** behind long CPU bursts. |
| **SJF / SRTF** | SJF: No / SRTF: Yes | **Yes** | Optimal average waiting time, impossible to know exact future burst length. |
| **Round Robin (RR)** | Yes (quantum $q$) | No | Good interactive response time; too small $q \implies$ context-switch thrashing; too large $q \implies$ degrades to FCFS. |
| **MLFQ (Multi-Level Feedback Queue)** | Yes | Mitigated via **priority boost** | Approximates SJF without knowing burst length: CPU-bound jobs sink to lower queues, interactive/I/O-bound jobs stay high. |
| **Linux CFS (Completely Fair Scheduler)** | Yes | No | Tracks **virtual runtime (`vruntime`)** in a Red-Black Tree ($O(\log N)$); schedules task with smallest `vruntime` weighted by `nice` value. |

---

## 4. Interview Edge Cases
- **Zombie vs. Orphan Process:**
  - *Zombie:* Child terminated, exit status still in process table because parent hasn't called `wait()`/`waitpid()`. Holds a PID slot (can exhaust PIDs), not memory.
  - *Orphan:* Parent died before child; child is re-parented to PID 1 (`init`/`systemd`), which reaps it on exit.
- **Priority Inversion:** Low-priority thread holds a lock needed by a high-priority thread while a medium-priority thread preempts the low-priority one. Fix: **Priority Inheritance** (low-priority holder temporarily inherits high priority).

---

## 5. Mastery Check (Required to Unlock Lesson 2)

1. Why is switching between two **threads of the same process** significantly faster than switching between two **separate processes** (specifically regarding caches and the TLB), and what happens if a child process created via `fork()` calls `printf("hi")` *without* a newline before another `fork()`?

---

## 6. Notes & Answers
*(Add your notes and Mastery Check answer here when ready.)*
