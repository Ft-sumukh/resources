# LLD Lesson 1: OOP Deep Dive & UML Class Diagrams

**Status:** Active | **Focus:** Abstraction, Encapsulation, Composition over Inheritance, UML

---

## 1. Core Design Principles

### Abstraction vs. Encapsulation
- **Abstraction:** Exposing *what* an object can do (stable interfaces/contracts) while hiding implementation mechanics (`Exporter::export(report)` without exposing PDF font buffers or CSV escaping state).
- **Encapsulation:** Protecting internal invariants by restricting direct state mutation. Invariants (e.g., a `Report` must have a non-empty title, sections remain ordered) are enforced through methods rather than public mutable fields.

### Composition over Inheritance
Inheritance couples a subclass tightly to its parent's internal behavior (fragile base-class problem) and explodes combinatorially when orthogonal behaviors mix:
- **Anti-pattern (Inheritance Explosion):** `PDFReport`, `CSVReport`, `CompressedPDFReport`, `EncryptedCompressedPDFReport`, `EncryptedCSVReport` — $2^N$ subclasses for $N$ optional capabilities.
- **Solution (Composition + Interfaces):** `Report` *has-a* `IExporter` (or wrapped transformation pipeline), decoupling content structure from output format and post-processing.

---

## 2. UML Class Relationships Reference

| Relationship | UML Notation | Lifecycle / Coupling | Example |
| :--- | :---: | :--- | :--- |
| **Generalization (Inheritance)** | `Sub ──▷ Base` | "Is-a" concrete hierarchy | `Dog ──▷ Animal` |
| **Realization (Interface)** | `Impl - -▷ Interface` | Implements behavioral contract | `PdfExporter - -▷ IExporter` |
| **Association** | `A ── B` | General "uses / knows-about" | `Student ── Course` |
| **Aggregation** | `Container ◇── Part` | Weak "has-a"; part outlives container | `Department ◇── Professor` |
| **Composition** | `Owner ◆── Part` | Strong "owns"; part dies with owner | `Report ◆── Section` |

---

## 3. Concrete Mini-Design Task: Document Exporter

Design a modular **Document Exporter** system in C++ or Python:
1. A `Report` owns zero or more `Section` objects (`Composition ◆──`).
2. `Report` delegates serialization to an injected `IExporter` interface (`PDF`, `CSV`, `Markdown`).
3. Optional post-processing steps (compression, encryption) compose cleanly without creating `PDFCompressedReport` subclasses.

### Target Class Structure (UML)

```mermaid
classDiagram
    class Report {
        -string title
        -vector~Section~ sections
        +addSection(title, body) void
        +export(exporter: IExporter, processors: IProcessor[]) bytes
    }
    class Section {
        -string heading
        -string content
    }
    class IExporter {
        <<interface>>
        +export(report: Report) bytes
    }
    class PdfExporter {
        +export(report: Report) bytes
    }
    class CsvExporter {
        +export(report: Report) bytes
    }
    class IProcessor {
        <<interface>>
        +process(data: bytes) bytes
    }
    class CompressProcessor {
        +process(data: bytes) bytes
    }
    class EncryptProcessor {
        +process(data: bytes) bytes
    }

    Report *-- Section : owns (Composition)
    Report ..> IExporter : uses
    Report ..> IProcessor : pipes through
    IExporter <|.. PdfExporter : implements
    IExporter <|.. CsvExporter : implements
    IProcessor <|.. CompressProcessor : implements
    IProcessor <|.. EncryptProcessor : implements
```

### Starter Signatures (Python / C++)

```python
from abc import ABC, abstractmethod
from dataclasses import dataclass

@dataclass(frozen=True)
class Section:
    heading: str
    content: str

class IExporter(ABC):
    @abstractmethod
    def export(self, title: str, sections: list[Section]) -> bytes:
        pass

class IProcessor(ABC):
    @abstractmethod
    def process(self, payload: bytes) -> bytes:
        pass
```

Your task: Implement `Report`, two concrete exporters (`PdfExporter`, `CsvExporter`), and two processors (`CompressProcessor`, `EncryptProcessor`) in C++ or Python, and explain why passing `Section` ownership to `Report` models Composition rather than Aggregation.

---

## 4. Mastery Check (Required to Unlock Lesson 2)

1. When should you use **Composition (`◆—`)** instead of **Aggregation (`◇—`)** in UML, and why does deep inheritance fail when features like `Compressed` and `Encrypted` can be combined independently?

---

## 5. Design & Notes
*(Add your class signatures, code, and Mastery Check answer here when ready.)*
