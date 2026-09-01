# ⚙️ Compiler Design for GATE CSE

> **Compiler Design is a compact 4–5 mark subject that directly builds upon Theory of Computation.**

---

## 📖 Standard Textbooks
- **Compilers: Principles, Techniques, and Tools (Dragon Book)** - Alfred V. Aho, Monica S. Lam, Ravi Sethi, Jeffrey D. Ullman

---

## 🎯 High-Yield Parsing & Code Gen Checklist
1. **Lexical Analysis**: Regular expressions, token generation, count of tokens in C snippet, handling comments and whitespace.
2. **Syntax Analysis (Parsing)**:
   - Top-Down Parsing: LL(1) parsing table construction, FIRST and FOLLOW sets computation, LL(1) grammar conflicts.
   - Bottom-Up Parsing: LR(0), SLR(1), LALR(1), CLR(1) item sets and parsing tables.
   - Power of Parsers: $	ext{LR}(0) \subset 	ext{SLR}(1) \subset 	ext{LALR}(1) \subset 	ext{CLR}(1)$.
   - Shift-Reduce (S-R) and Reduce-Reduce (R-R) conflicts.
3. **Syntax-Directed Translation (SDT)**:
   - S-Attributed definitions (evaluated bottom-up using synthesized attributes only).
   - L-Attributed definitions (allows synthesized and restricted inherited attributes from left siblings).
4. **Intermediate Code Generation (ICG)**: Three-Address Code (TAC), Quadruples, Triples, Indirect Triples, DAG representation of expressions.
5. **Code Optimization**: Basic blocks identification, Control Flow Graphs (CFG), Loop optimizations (Code motion, Loop unrolling, Loop jamming), Common subexpression elimination, Dead code elimination.

---

## 🔗 Practice & PYQs
- **[GateOverflow Compiler Design PYQs](https://gateoverflow.in/questions/compiler-design)** | Last Verified: `2026-09-01`
