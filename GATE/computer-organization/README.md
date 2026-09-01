# 🖥️ Computer Organization and Architecture (COA) for GATE CSE

> **COA is a high-rigor subject. Scoring requires mastery of Pipelining, Cache Mapping, and Memory Interleaving.**

---

## 📖 Standard Textbooks
- **Computer Organization and Embedded Systems** - Carl Hamacher, Zvonko Vranesic, Safwat Zaky
- **Computer Organization and Design: The Hardware/Software Interface** - David A. Patterson & John L. Hennessy
- **Computer System Architecture** - M. Morris Mano

---

## 🎯 Key Topics & Mathematical Formulas
1. **Machine Instructions & Addressing Modes**: Immediate, Direct, Indirect, Register Indirect, Indexed, Base-Register, Relative addressing.
2. **Instruction Pipelining**:
   - Speedup $S = rac{n \cdot k}{k + n - 1}$ (Ideal speedup $= k$ stages).
   - Stalls due to Structural Hazards, Data Hazards (RAW, WAR, WAW), and Control Hazards (Branches).
   - Branch penalty reduction using branch prediction and delayed branching.
3. **Memory Hierarchy & Cache Memory**:
   - Direct Mapped Cache: Tag bits, Index bits, Block offset bits.
   - Set-Associative Cache ($k$-way): Set Index bits $= \log_2(	ext{Number of Sets})$.
   - Fully Associative Cache: Tag bits + Block offset bits.
   - Average Memory Access Time (AMAT):
     $$	ext{AMAT} = t_{	ext{cache}} + (1 - h) \cdot 	ext{Miss Penalty}$$
   - Multi-level cache (L1, L2, Main Memory) AMAT formulas.
4. **Secondary Storage & I/O**: Interrupt driven I/O vs DMA (Cycle stealing mode vs Burst mode).

---

## 🔗 Practice & PYQs
- **[GateOverflow COA PYQs](https://gateoverflow.in/questions/computer-organization)** | Last Verified: `2026-09-01`
