# Implementation and Unicode behavior

Nepali DevKit currently contains four small string utilities in `src/nepali_devkit/`: two digit translations and two Unicode helpers. The functions are deterministic transformations; they do not transliterate text, identify a language, or implement Nepali locale conventions.

```mermaid
flowchart LR
  S[Python string] --> D{Operation}
  D -->|ASCII 0–9| N[Devanagari ०–९]
  D -->|Devanagari ०–९| A[ASCII 0–9]
  D -->|Normalization form| U[unicodedata.normalize]
  D -->|Script presence| B[U+0900–U+097F scan]
```

## Digit conversion

`str.maketrans` constructs fixed one-character mappings. `str.translate` preserves every other code point. Thus `to_nepali_digits("2083")` changes the digits and leaves punctuation, Latin text, and whitespace intact. This is not number parsing: signs, decimal separators, grouping, currency, and calendar systems are not interpreted.

## Unicode normalization

`normalize_nepali_text` delegates to Python's Unicode database and accepts NFC, NFD, NFKC, and NFKD. Canonically equivalent strings may have different code-point sequences before normalization. Compatibility forms (NFKC/NFKD) can fold distinctions and should only be selected for a task with a documented reason. NFC is a practical default for comparison, not a complete Nepali text-cleaning policy.

## Script-block detection

`contains_devanagari` checks whether any code point falls in U+0900–U+097F. Several languages use Devanagari, and Unicode characters associated with a script may be outside a single block. The return value means “contains a code point in this block,” not “is Nepali.”

## Extension guidance

Locale-sensitive number or date functions need a stated convention, round-trip behavior, and authoritative examples. Transliteration requires a declared mapping and treatment of ambiguity. Add such features only with tests for combining marks, punctuation, mixed scripts, empty strings, and unexpected types. The current package has no external runtime dependency; tests are in `tests/`.
