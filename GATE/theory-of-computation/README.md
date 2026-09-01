# 🔄 Theory of Computation (TOC) for GATE CSE

> **TOC is purely mathematical and highly rewarding once Chomsky Hierarchy and Automata constructions are mastered.**

---

## 📖 Standard Textbooks
- **Introduction to the Theory of Computation (3rd Edition)** - Michael Sipser
- **An Introduction to Formal Languages and Automata** - Peter Linz
- **Introduction to Automata Theory, Languages, and Computation** - John E. Hopcroft, Rajeev Motwani, Jeffrey D. Ullman

---

## 🎯 Chomsky Hierarchy & Closure Properties Matrix

```
┌────────────────────────────────────────────────────────────────────────┐
│                        CHOMSKY HIERARCHY OF LANGUAGES                  │
├───────┬───────────────────────────────┬───────────────────────────────┤
│ Type  │ Language                      │ Automaton                     │
├───────┼───────────────────────────────┼───────────────────────────────┤
│ Type 3│ Regular Language              │ Deterministic / NFA (Finite)  │
│ Type 2│ Context-Free Language (CFL)   │ Pushdown Automaton (PDA)      │
│ Type 1│ Context-Sensitive (CSL)       │ Linear Bounded Automaton (LBA)│
│ Type 0│ Recursively Enumerable (REL)  │ Turing Machine (TM)           │
└───────┴───────────────────────────────┴───────────────────────────────┘
```

### Decidability & Undecidability Highlights:
- **Regular Languages**: Membership, Emptiness, Equivalence, Finiteness are ALL **Decidable**.
- **CFLs**: Membership and Emptiness are **Decidable**; Equivalence and Ambiguity are **Undecidable**.
- **Turing Machines**: Halting Problem ($H_{	ext{TM}}$) is Undecidable (Recursively Enumerable but not Recursive).
- **Rice's Theorem**: Any non-trivial semantic property of the language recognized by a Turing machine is undecidable.

---

## 🔗 Practice & PYQs
- **[GateOverflow Theory of Computation PYQs](https://gateoverflow.in/questions/theory-of-computation)** | Last Verified: `2026-09-01`
