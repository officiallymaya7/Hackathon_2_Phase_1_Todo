---

description: "Task list template for feature implementation"
---

# Tasks: Todo In-Memory Python Console Application (Basic Level)

**Input**: Design documents from `/specs/001-todo-app-basic/`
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

- [X] T001 Create project structure per implementation plan with src/, models/, services/, cli/ directories

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [X] T002 Create Task model class in src/models/task.py with id, title, description, completed fields
- [X] T003 [P] Create TaskManager service in src/services/task_manager.py with in-memory storage dictionary
- [X] T004 Create main CLI application entry point in src/cli/main.py with basic argument parsing
- [X] T005 Implement unique ID generation mechanism in TaskManager service

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add a new task to their todo list with a required title and optional description

**Independent Test**: Can be fully tested by adding a task with a title and verifying it appears in the task list with a unique ID and incomplete status.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T006 [P] [US1] Create basic test to verify adding a task with title creates a task with unique ID and incomplete status
- [ ] T007 [P] [US1] Create test to verify adding a task with title and description stores both correctly

### Implementation for User Story 1

- [X] T008 [P] [US1] Implement add_task method in TaskManager service with validation for title length (1-100 chars)
- [X] T009 [US1] Implement CLI command handler for 'add' command in main.py
- [X] T010 [US1] Connect CLI 'add' command to TaskManager.add_task method
- [X] T011 [US1] Add error handling for invalid title length in add_task method
- [X] T012 [US1] Add confirmation message output when task is successfully added

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Task List (Priority: P1)

**Goal**: Allow users to view all tasks in a readable list format showing ID, title, description, and completion status

**Independent Test**: Can be fully tested by adding several tasks and then viewing the complete task list to verify all tasks are displayed correctly.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T013 [P] [US2] Create test to verify viewing task list shows all tasks with ID, title, description, and status
- [ ] T014 [P] [US2] Create test to verify appropriate message when no tasks exist

### Implementation for User Story 2

- [X] T015 [P] [US2] Implement get_all_tasks method in TaskManager service
- [X] T016 [US2] Implement CLI command handler for 'list' command in main.py
- [X] T017 [US2] Connect CLI 'list' command to TaskManager.get_all_tasks method
- [X] T018 [US2] Format task display according to specification in quickstart.md
- [X] T019 [US2] Handle case where no tasks exist in the list

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task (Priority: P2)

**Goal**: Allow users to update the title or description of an existing task by its ID

**Independent Test**: Can be fully tested by adding a task, updating its title or description, and verifying the changes are reflected when viewing the task list.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T020 [P] [US3] Create test to verify updating task title by ID changes the title correctly
- [ ] T021 [P] [US3] Create test to verify updating task description by ID changes the description correctly

### Implementation for User Story 3

- [X] T022 [P] [US3] Implement update_task method in TaskManager service with validation
- [X] T023 [US3] Implement CLI command handler for 'update' command in main.py
- [X] T024 [US3] Connect CLI 'update' command to TaskManager.update_task method
- [X] T025 [US3] Add error handling for invalid task ID in update_task method
- [X] T026 [US3] Add error handling for invalid title length in update_task method

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Task (Priority: P2)

**Goal**: Allow users to delete a task by its ID

**Independent Test**: Can be fully tested by adding a task, deleting it by its ID, and verifying it no longer appears in the task list.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T027 [P] [US4] Create test to verify deleting a task by ID removes it from storage
- [ ] T028 [P] [US4] Create test to verify appropriate error message when deleting non-existent task ID

### Implementation for User Story 4

- [X] T029 [P] [US4] Implement delete_task method in TaskManager service
- [X] T030 [US4] Implement CLI command handler for 'delete' command in main.py
- [X] T031 [US4] Connect CLI 'delete' command to TaskManager.delete_task method
- [X] T032 [US4] Add error handling for invalid task ID in delete_task method
- [X] T033 [US4] Add confirmation message output when task is successfully deleted

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Mark Task Complete/Incomplete (Priority: P2)

**Goal**: Allow users to toggle a task's completion status by its ID

**Independent Test**: Can be fully tested by adding a task, toggling its completion status, and verifying the change is reflected when viewing the task list.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T034 [P] [US5] Create test to verify marking incomplete task as complete updates status correctly
- [ ] T035 [P] [US5] Create test to verify marking complete task as incomplete updates status correctly

### Implementation for User Story 5

- [X] T036 [P] [US5] Implement mark_task_status method in TaskManager service
- [X] T037 [US5] Implement CLI command handler for 'mark' command in main.py
- [X] T038 [US5] Connect CLI 'mark' command to TaskManager.mark_task_status method
- [X] T039 [US5] Add error handling for invalid task ID in mark_task_status method
- [X] T040 [US5] Add error handling for invalid status value in mark_task_status method

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T041 [P] Add comprehensive error handling for all invalid inputs across all commands
- [X] T042 Add input validation for all CLI commands to prevent invalid data entry
- [X] T043 [P] Add graceful handling of edge cases identified in spec.md
- [X] T044 [P] Improve user experience with clearer prompts and messages
- [X] T045 Run quickstart.md validation to ensure all commands work as documented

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
Task: "Create basic test to verify adding a task with title creates a task with unique ID and incomplete status"
Task: "Create test to verify adding a task with title and description stores both correctly"

# Launch all implementation for User Story 1 together:
Task: "Implement add_task method in TaskManager service with validation for title length (1-100 chars)"
Task: "Implement CLI command handler for 'add' command in main.py"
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