---

description: "Task list template for feature implementation"
---

# Tasks: Todo App Intermediate Features

**Input**: Design documents from `/specs/002-todo-app-intermediate/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Update Task model in src/models/task.py to include priority and tags fields

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [ ] T002 [P] Extend Task model validation to include priority and tags constraints
- [ ] T003 [P] Update TaskManager service to handle extended Task properties
- [ ] T004 Enhance CLI argument parsing to support new commands and options
- [ ] T005 Implement search functionality in TaskManager service
- [ ] T006 Implement filtering functionality in TaskManager service
- [ ] T007 Implement sorting functionality in TaskManager service

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Task with Priority and Tags (Priority: P1) 🎯 MVP

**Goal**: Enable users to add a new task with priority level and tags to better organize and categorize tasks

**Independent Test**: Can be fully tested by adding a task with priority and tags and verifying they appear in the task list.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T008 [P] [US1] Create test to verify adding a task with priority and tags stores them correctly
- [ ] T009 [P] [US1] Create test to verify adding a task without priority assigns default priority
- [ ] T010 [P] [US1] Create test to verify adding a task without tags results in empty tags list

### Implementation for User Story 1

- [ ] T011 [P] [US1] Update add_task method in TaskManager to accept priority and tags parameters
- [ ] T012 [US1] Implement CLI command handler for extended 'add' command in main.py
- [ ] T013 [US1] Connect CLI 'add' command to TaskManager.add_task method with new parameters
- [ ] T014 [US1] Add validation for priority values (High, Medium, Low) in add_task method
- [ ] T015 [US1] Add validation for tags count (max 10 per task) in add_task method
- [ ] T016 [US1] Update task display format to show priority and tags

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Search Tasks by Keyword (Priority: P1)

**Goal**: Allow users to search tasks by keyword in title or description to quickly find specific tasks among many

**Independent Test**: Can be fully tested by adding multiple tasks with different keywords and then searching for specific terms.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T017 [P] [US2] Create test to verify searching returns tasks with keyword in title
- [ ] T018 [P] [US2] Create test to verify searching returns tasks with keyword in description
- [ ] T019 [P] [US2] Create test to verify case-insensitive search matching

### Implementation for User Story 2

- [ ] T020 [P] [US2] Implement search_tasks method in TaskManager service with case-insensitive matching
- [ ] T021 [US2] Implement CLI command handler for 'search' command in main.py
- [ ] T022 [US2] Connect CLI 'search' command to TaskManager.search_tasks method
- [ ] T023 [US2] Add error handling for empty search queries
- [ ] T024 [US2] Format search results display consistently with other list views

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Filter Tasks by Criteria (Priority: P2)

**Goal**: Allow users to filter tasks by completion status, priority, or tag to focus on specific subsets of tasks

**Independent Test**: Can be fully tested by adding tasks with different statuses, priorities, and tags, then applying filters.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T025 [P] [US3] Create test to verify filtering by completion status works correctly
- [ ] T026 [P] [US3] Create test to verify filtering by priority level works correctly
- [ ] T027 [P] [US3] Create test to verify filtering by tag works correctly

### Implementation for User Story 3

- [ ] T028 [P] [US3] Implement filter_tasks method in TaskManager service with multiple filter options
- [ ] T029 [US3] Implement CLI command handler for filtering options in main.py
- [ ] T030 [US3] Connect filtering options to TaskManager.filter_tasks method
- [ ] T031 [US3] Add support for combining multiple filters (AND logic)
- [ ] T032 [US3] Add error handling for invalid filter criteria

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Sort Tasks (Priority: P2)

**Goal**: Allow users to sort tasks by priority, alphabetical title, or creation order to view them in an organized manner

**Independent Test**: Can be fully tested by adding multiple tasks and then applying different sorting methods.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T033 [P] [US4] Create test to verify sorting by priority works correctly
- [ ] T034 [P] [US4] Create test to verify sorting by title alphabetically works correctly
- [ ] T035 [P] [US4] Create test to verify sorting by creation order works correctly

### Implementation for User Story 4

- [ ] T036 [P] [US4] Implement sort_tasks method in TaskManager service with multiple sort options
- [ ] T037 [US4] Implement CLI command handler for sorting options in main.py
- [ ] T038 [US4] Connect sorting options to TaskManager.sort_tasks method
- [ ] T039 [US4] Preserve original storage order when no explicit sorting is requested
- [ ] T040 [US4] Add error handling for invalid sort criteria

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Update Task Priority and Tags (Priority: P2)

**Goal**: Allow users to update the priority level and tags of existing tasks to reorganize tasks as needs change

**Independent Test**: Can be fully tested by adding a task, updating its priority and tags, and verifying the changes are reflected when viewing the task list.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T041 [P] [US5] Create test to verify updating task priority works correctly
- [ ] T042 [P] [US5] Create test to verify updating task tags works correctly
- [ ] T043 [P] [US5] Create test to verify updating both priority and tags simultaneously works correctly

### Implementation for User Story 5

- [ ] T044 [P] [US5] Implement update_task_priority_tags method in TaskManager service
- [ ] T045 [US5] Implement CLI command handler for update options in main.py
- [ ] T046 [US5] Connect update options to TaskManager.update_task_priority_tags method
- [ ] T047 [US5] Add validation for updated priority values
- [ ] T048 [US5] Add validation for updated tags count (max 10 per task)

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T049 [P] Update all CLI commands to maintain backward compatibility with basic features
- [ ] T050 Add comprehensive error handling for all new features across all commands
- [ ] T051 [P] Add input validation for all new CLI commands to prevent invalid data entry
- [ ] T052 [P] Add graceful handling of edge cases identified in spec.md
- [ ] T053 Run quickstart.md validation to ensure all new commands work as documented

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Create test to verify adding a task with priority and tags stores them correctly"
Task: "Create test to verify adding a task without priority assigns default priority"
Task: "Create test to verify adding a task without tags results in empty tags list"

# Launch all implementation for User Story 1 together:
Task: "Update add_task method in TaskManager to accept priority and tags parameters"
Task: "Implement CLI command handler for extended 'add' command in main.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence