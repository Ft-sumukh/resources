# LLD Lesson 1: OOP Deep Dive & UML Class Diagrams

**Status:** Active

## Core Principles
- **Abstraction & Encapsulation:** Expose stable behavioral contracts while hiding internal invariants and mutable state.
- **Composition over Inheritance:** Avoid the fragile base-class problem and combinatorial subclass explosion ("has-a" via injected behavior interfaces rather than deep "is-a" hierarchies).
- **UML Class Relationships:**
  - Association (`—`)
  - Aggregation (`◇—`, weak ownership)
  - Composition (`◆—`, strong lifecycle ownership)
  - Generalization (`◁—`, inheritance)
  - Realization (`◁- -`, interface implementation)

## Concrete Mini-Design Task
Design a **Document Exporter** model in C++ or Python + a text/ASCII UML diagram:
- A `Report` owns multiple `Section` objects (strong lifecycle ownership).
- A `Report` can be exported to PDF, CSV, or Markdown, with optional compression/encryption applied.
- Define class signatures/interfaces (`IExporter`, `Report`, `Section`) using **composition** rather than inheritance (`PDFCompressedReport`, `CSVEncryptedReport` anti-pattern), and explicitly label the UML relationships.

## Mastery Check
- When should you use **Composition (`◆—`)** instead of **Aggregation (`◇—`)** in UML, and why does deep inheritance fail when features like `Compressed` and `Encrypted` can be combined independently?

## Your Design & Notes
*(Pending completion)*
