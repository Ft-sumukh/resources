# 🗄️ Database Management Systems (DBMS) for GATE CSE

> **DBMS is one of the most scoring sections in GATE. Focus on Relational Algebra, SQL queries, Normalization, and Serializability.**

---

## 📖 Standard Reference Books
- **Database System Concepts (7th Edition)** - Silberschatz, Korth, Sudarshan
- **Fundamentals of Database Systems** - Elmasri, Navathe

---

## 🎯 Core Concepts & High-Yield Formulas
1. **ER-Model**: Entity sets, attributes, cardinality ratios, participation constraints, converting ER diagrams to minimal relational tables.
2. **Relational Algebra & Calculus**: Selection ($\sigma$), Projection ($\pi$), Cartesian Product ($	imes$), Natural Join ($owtie$), Division ($\div$), Tuple Relational Calculus (TRC), Domain Relational Calculus (DRC).
3. **SQL**: `GROUP BY`, `HAVING`, `JOIN` conditions, Subqueries, Aggregate functions, `NULL` value logic.
4. **Functional Dependencies & Normalization**:
   - Attribute closure computation.
   - Minimal cover (Canonical cover).
   - Candidate keys determination.
   - **1NF**: Atomic values.
   - **2NF**: No partial dependency ($X 	o A$ where $X$ is proper subset of candidate key and $A$ is non-prime).
   - **3NF**: For every $X 	o A$, $X$ is super key OR $A$ is prime attribute. (Always lossless and dependency preserving).
   - **BCNF**: For every $X 	o A$, $X$ must be super key.
5. **Transactions & Concurrency Control**:
   - ACID properties.
   - Conflict Serializability (Precedence Graph / Serialization Graph cycle detection).
   - View Serializability & Blind writes.
   - Recoverability (Recoverable vs Avoids Cascading Aborts vs Strict).
   - 2-Phase Locking (2PL) & Strict 2PL (guarantees conflict serializability).
6. **Indexing**: B-Trees and B+ Trees order, maximum/minimum keys per node, tree height calculation.

---

## 🔗 Practice & PYQs
- **[GateOverflow DBMS PYQs](https://gateoverflow.in/questions/databases)** | Last Verified: `2026-09-01`
