<!-- 
Sync Impact Report:
Version change: N/A -> 1.0.0
Modified principles: None (new constitution)
Added sections: All principles and sections (new constitution)
Removed sections: None
Templates requiring updates: 
  - ✅ plan-template.md - Constitution Check section will now reference new principles
  - ✅ spec-template.md - Should align with new principles
  - ✅ tasks-template.md - Should align with new principles
Follow-up TODOs: 
  - RATIFICATION_DATE needs to be set to actual ratification date when known
-->
# AI-Native Todo Application Constitution

## Core Principles

### Spec-Driven Development
No code without approved specifications; All features must be documented in specs before implementation begins; Specifications serve as the single source of truth for requirements and acceptance criteria.

### Agentic Development Workflow
Follow the spec → plan → tasks → implementation workflow; Use AI agents for all development activities; Maintain deterministic and reproducible development processes.

### AI-Assisted Implementation
All code generated via Claude Code or equivalent AI tools; No manual coding allowed; Maintain clean, readable, and maintainable Python architecture.

### Incremental Evolution
Progressive feature evolution across defined levels (Basic → Intermediate → Advanced); Each phase builds upon the previous one; Strict scope limitation to active phase requirements.

### Clean Code Standards
Follow Python clean code conventions and modular design; Console output must be clear, consistent, and user-friendly; All task operations must use stable, unique task IDs.

### Deterministic Reproducibility
Ensure all development processes are deterministic and reproducible; Maintain consistent environments using UV for environment management; Document all changes in specs-history for auditability.

## Technology Stack and Constraints
Language: Python 3.13+; Runtime: Console-based (CLI); Storage: Phase I uses in-memory only, no databases or files unless specified in later phases; Tools: UV for environment management, Claude Code for implementation, Spec-Kit Plus for specifications.

## Development Workflow
Each feature must belong to a defined level and phase; Every change must be documented in specs-history; Use stable, unique task IDs for all operations; Follow the agentic workflow of spec → plan → tasks → implementation.

## Governance
All pull requests and reviews must verify compliance with this constitution; All development must follow the agentic workflow; Code reviews must ensure adherence to clean code standards and spec compliance; Use this constitution as the ultimate authority for development decisions.

**Version**: 1.0.0 | **Ratified**: TODO(RATIFICATION_DATE): Original adoption date unknown | **Last Amended**: 2026-01-11