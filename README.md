# Finance Calculator

A modular, extensible funancial calulation engine.

This project aims to provide a clean, scalable and well-structured framework for simulating
various types of financial products, such as fixed-income instruments (CDI, bonds),
equities, taxes, portfolio projections and more.

The architecture follows a clean layered approach:

- **Core Layer:** shared types, abstractions and utilities
- **Calculator Layer:** each financial product has its own isolated module
- **Data Provider Layer:** integrations for real-word data (e.g., CDI from APIs)
- **Interface Layer:** CLI and future HTTP API

## Project Goals

1. Provide accurate and reproducible financial calculations.
2. Suport Brasilian products first (CDI, IR regressivo, Tesouro Direto).
3. Expand to global instruments (stocks, bonds, FX, crypto).
4. Maintain strict modularity and testability.
5. Offer a foundation that can evolve into a public API of SaaS tool.

## Status

`v0.1.0 - Project skeleton created`

## Structure

```
finance_calculator
├── core/ # base contracts, datatypes
├── calculators/ # CDI, bonds, taxes, equities, etc.
├── data_providers/ # CDI, stock data, FX, etc.
├── cli/ # command-line interface
├── api/ # future HTTP API
└── tests/ # unit tests
```

## Next Steps

**Implement Tests for initial CDI calcultor**

## License

MIT
