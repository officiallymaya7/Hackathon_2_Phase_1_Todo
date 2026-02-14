# Research: Todo App Intermediate Features

## Decision: Extended Task data structure with priority and tags
**Rationale**: Extending the existing Task class with priority and tags properties maintains backward compatibility while adding the required organizational features. This approach allows for efficient storage and retrieval of the additional properties without restructuring the entire data model.

**Alternatives considered**: 
- Separate metadata storage: Would complicate queries and joins
- JSON metadata field: Would make filtering and sorting more complex

## Decision: Search algorithm implementation
**Rationale**: Implementing a simple linear search with case-insensitive matching provides good performance for up to 100 tasks in memory and meets the requirement of no external libraries. For the expected scale, O(n) complexity is acceptable.

**Alternatives considered**:
- Pre-indexed search: Would require more memory and complexity for a simple feature
- Regex-based search: Would be overkill for basic keyword matching
- Third-party search libraries: Against constraints of no external libraries

## Decision: Filter combination strategy
**Rationale**: Implementing filters as a chain of conditional checks allows for flexible combination of multiple filters (AND logic) while keeping the implementation simple and readable. This approach processes each task once with all applicable filters.

**Alternatives considered**: 
- Boolean logic operators (AND/OR): Would add complexity beyond requirements
- Separate filter functions: Would require multiple passes through the data

## Decision: Sorting implementation
**Rationale**: Using Python's built-in sorted() function with custom key functions provides efficient sorting with minimal code. The approach supports all required sorting methods (priority, alphabetical, creation order) and maintains good performance for the expected scale.

**Alternatives considered**:
- Custom sorting algorithms: Unnecessary complexity for the scale
- Pre-sorted indexes: Would require more memory and maintenance overhead