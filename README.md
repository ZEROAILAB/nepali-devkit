<div align="center">

  <img src="https://raw.githubusercontent.com/ZEROAILAB/ZEROAILAB/main/zero-ai-lab.svg" alt="ZERO AI Lab" width="320"/>

  <h1>Nepali DevKit</h1>
  <p><strong>A lightweight Python toolkit for building Nepali-language software.</strong></p>
  <p>
    <a href="https://github.com/ZEROAILAB"><img src="https://img.shields.io/badge/ZERO%20AI%20LAB-RESEARCH-0E7490?style=for-the-badge" alt="ZERO AI Lab"/></a>
    <img src="https://img.shields.io/badge/category-Developer%20Tools-334155?style=for-the-badge" alt="Developer Tools"/>
    <img src="https://img.shields.io/badge/status-early%20development-64748B?style=for-the-badge" alt="early development"/>
  </p>
  <p><a href="https://github.com/ZEROAILAB">Organization</a> · <a href="https://github.com/ZEROAILAB/nepali-devkit">Repository</a></p>

</div>

---

A lightweight Python toolkit for building Nepali-language software.

**Version:** 0.1.0  
**Status:** Early development  
**Python:** 3.9+

## Features

- Convert ASCII digits to Devanagari digits.
- Convert Devanagari digits to ASCII digits.
- Normalize Unicode text using standard normalization forms.
- Detect characters in the Devanagari Unicode block.

## Installation

Clone the repository:

    git clone https://github.com/ZEROAILAB/nepali-devkit.git
    cd nepali-devkit
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -e .

## Quick Start

    from nepali_devkit import (
        to_nepali_digits,
        to_ascii_digits,
        normalize_nepali_text,
        contains_devanagari,
    )

    print(to_nepali_digits("2083"))
    print(to_ascii_digits("२०८३"))
    print(normalize_nepali_text("नेपाल"))
    print(contains_devanagari("नेपाल"))

## API

| Function | Description |
|---|---|
| to_nepali_digits(text) | Converts ASCII digits to Devanagari |
| to_ascii_digits(text) | Converts Devanagari digits to ASCII |
| normalize_nepali_text(text, form="NFC") | Applies Unicode normalization |
| contains_devanagari(text) | Detects Devanagari Unicode characters |

Devanagari detection is not language identification. Multiple languages use this script.

## Tests

Run:

    python -m unittest discover -s tests -v

## Roadmap

- [x] Nepali and ASCII digit conversion
- [x] Unicode normalization
- [x] Devanagari detection
- [ ] Nepali number and currency formatting
- [ ] Bikram Sambat date utilities
- [ ] Transliteration utilities
- [ ] JavaScript implementation

Calendar and locale-sensitive features will require documented conventions, reliable reference data and tests.

Implementation details and Unicode caveats: [docs/architecture.md](docs/architecture.md).

## Contributing

Contributions from developers, researchers and Nepali language communities are welcome.

Please submit issues and pull requests with clear examples and tests.

## License

MIT License. See LICENSE.

---

Maintained by [ZERO AI Lab](https://github.com/ZEROAILAB).
