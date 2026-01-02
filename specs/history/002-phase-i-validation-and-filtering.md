# Phase I - Todo Console Application Specification

## 1. Specification Information

- **Spec ID:** 002
- **Phase:** I - In-Memory Todo Console App
- **Version:** 1.1
- **Date:** 2025-12-29
- **Changes from 001:**
  - Added title length validation (1-200 characters)
  - Added description length validation (max 1000 characters)
  - Added status filtering to View Tasks feature

## 2. Purpose

This specification defines the complete functional requirements for Phase I of the Todo application - a Python console-based task management system with in-memory storage.

## 3. Data Model

### Task Entity

Each task MUST have the following attributes:

| Field       | Type    | Description                                      | Required | Constraints            |
|-------------|---------|--------------------------------------------------|----------|------------------------|
| id          | int     | Unique identifier (auto-incremented, starts at 1) | Yes      | Auto-generated         |
| title       | str     | Short task title                                 | Yes      | 1-200 characters      |
| description | str     | Optional task details                            | No       | Max 1000 characters   |
| completed   | bool    | Completion status (False = pending)              | No       | Defaults to False     |

### Constraints

- `id` is auto-generated, cannot be set manually
- `title` must be 1-200 characters (whitespace-only is invalid)
- `description` maximum 1000 characters, defaults to empty string
- `completed` defaults to False (pending) when task is created
- All tasks stored in memory only (no persistence)

## 4. Required Features

### 4.1 Add Task

**Menu Option:** 1

**Flow:**
1. Display: `Add a new task`
2. Prompt user: `Enter task title:`
3. Read input and validate title:
   - Must be 1-200 characters
   - Cannot be whitespace-only
4. If title is invalid:
   - If empty/whitespace: `Error: Title cannot be empty. Please try again.`
   - If >200 characters: `Error: Title must be 200 characters or less. Please try again.`
   - Return to main menu
5. Prompt user: `Enter task description (optional):`
6. Read input (can be empty)
7. Validate description:
   - If >1000 characters: `Error: Description must be 1000 characters or less. Please try again.`
   - Return to main menu
8. Create new task:
   - Auto-generate unique ID (increment from highest existing ID)
   - Set title to user input
   - Set description to user input (or empty string)
   - Set completed to False
9. Add task to memory store
10. Display: `Task added successfully! ID: {id}`
11. Return to main menu

**Example:**
```
Add a new task
Enter task title: Buy groceries
Enter task description (optional): Milk, eggs, bread
Task added successfully! ID: 1
```

**Error Handling:**
- Empty/whitespace title: `Error: Title cannot be empty. Please try again.`
- Title >200 characters: `Error: Title must be 200 characters or less. Please try again.`
- Description >1000 characters: `Error: Description must be 1000 characters or less. Please try again.`

### 4.2 View Task List

**Menu Option:** 2

**Flow:**
1. Check if task list is empty
2. If empty:
   - Display: `No tasks found. Add a task to get started.`
   - Return to main menu
3. If tasks exist:
   - Display header: `--- Task List ---`
   - Prompt for filter: `Filter by status (all/complete/pending, press Enter for all):`
   - Read input and determine filter:
     - "all", empty, or invalid: show all tasks
     - "complete": show only completed tasks
     - "pending": show only pending tasks
   - Display matching tasks in format:
     ```
     [{id}] {title}
         Description: {description or "(none)"}
         Status: {complete or pending}
     ```
   - Display count: `Showing {count} task(s) (filtered: {filter})`
4. Return to main menu

**Example:**
```
--- Task List ---
Filter by status (all/complete/pending, press Enter for all): pending

[1] Buy groceries
    Description: Milk, eggs, bread
    Status: pending
[3] Call mom
    Description: (none)
    Status: pending

Showing 2 task(s) (filtered: pending)
```

**Error Handling:**
If filter input is invalid (not "all", "complete", or "pending"), treat as "all".

### 4.3 Update Task

**Menu Option:** 3

**Flow:**
1. Display: `Update a task`
2. Display current task list (short format): `[{id}] {title}`
3. Prompt user: `Enter task ID to update:`
4. Parse input as integer
5. Validate task exists
6. If task doesn't exist:
   - Display: `Error: Task with ID {id} not found.`
   - Return to main menu
7. If task exists:
   - Display current task details
   - Prompt user: `Enter new title (press Enter to keep current):`
   - Read input
   - If input is not empty:
     - Validate: must be 1-200 characters, not whitespace-only
     - If invalid, display appropriate error and return to main menu
     - Update title
   - Prompt user: `Enter new description (optional, press Enter to keep current):`
   - Read input
   - If input is not empty:
     - Validate: must be max 1000 characters
     - If invalid, display appropriate error and return to main menu
     - Update description
   - Display: `Task {id} updated successfully!`
   - Return to main menu

**Example:**
```
Update a task
[1] Buy groceries
[2] Walk the dog
Enter task ID to update: 1

Current task:
    Title: Buy groceries
    Description: Milk, eggs, bread

Enter new title (press Enter to keep current): Buy weekly groceries
Enter new description (optional, press Enter to keep current):
Task 1 updated successfully!
```

**Error Handling:**
- Invalid ID format: `Error: Invalid ID format. Please enter a number.`
- Task not found: `Error: Task with ID {id} not found.`
- Empty/whitespace title: `Error: Title cannot be empty. Please try again.`
- Title >200 characters: `Error: Title must be 200 characters or less. Please try again.`
- Description >1000 characters: `Error: Description must be 1000 characters or less. Please try again.`

### 4.4 Delete Task

**Menu Option:** 4

**Flow:**
1. Display: `Delete a task`
2. Display current task list (short format): `[{id}] {title}`
3. Prompt user: `Enter task ID to delete:`
4. Parse input as integer
5. Validate task exists
6. If task doesn't exist:
   - Display: `Error: Task with ID {id} not found.`
   - Return to main menu
7. If task exists:
   - Store task title for confirmation
   - Remove task from list
   - Display: `Task "{title}" has been deleted.`
   - Return to main menu

**Example:**
```
Delete a task
[1] Buy groceries
[2] Walk the dog
Enter task ID to delete: 2
Task "Walk the dog" has been deleted.
```

**Error Handling:**
- Invalid ID format: `Error: Invalid ID format. Please enter a number.`
- Task not found: `Error: Task with ID {id} not found.`

### 4.5 Toggle Complete

**Menu Option:** 5

**Flow:**
1. Display: `Toggle task completion status`
2. Display current task list (short format): `[{id}] {title} ({complete or pending})`
3. Prompt user: `Enter task ID to toggle completion:`
4. Parse input as integer
5. Validate task exists
6. If task doesn't exist:
   - Display: `Error: Task with ID {id} not found.`
   - Return to main menu
7. If task exists:
   - Toggle completed status (True -> False, False -> True)
   - Determine new status: "complete" or "pending"
   - Display: `Task {id} "{title}" marked as {status}.`
   - Return to main menu

**Example:**
```
Toggle task completion status
[1] Buy groceries (pending)
[2] Walk the dog (complete)
Enter task ID to toggle completion: 1
Task 1 "Buy groceries" marked as complete.
```

**Error Handling:**
- Invalid ID format: `Error: Invalid ID format. Please enter a number.`
- Task not found: `Error: Task with ID {id} not found.`

### 4.6 Exit

**Menu Option:** 6

**Flow:**
1. Display: `Goodbye!`
2. Exit program (exit code 0)

## 5. Main Menu

### Menu Display

The main menu is displayed at program start and after each operation:

```
=== Todo Console App ===

1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Complete
6. Exit

Select an option (1-6):
```

### Error Handling - General

**Invalid Menu Option:**
If user enters a non-numeric value or value outside 1-6:
- Display: `Invalid option. Please select a number between 1 and 6.`
- Return to main menu

### Input Validation Rules

1. Task ID must be a valid positive integer
2. Title must be 1-200 characters (not empty, not whitespace-only)
3. Description must be max 1000 characters
4. Menu options must be integers 1-6
5. All error messages are prefixed with "Error:"
6. No fatal crashes on user error

## 6. Output Formatting Guidelines

- Use consistent indentation (4 spaces for nested content)
- Task IDs in list views are displayed with brackets: `[1]`
- Status values display as lowercase: "complete" or "pending"
- Empty descriptions display as: `Description: (none)`
- All output should be human-readable and clearly formatted

## 7. Quality Requirements

- Code must run without runtime errors
- All features must be testable via console interaction
- Clear separation between data model, CLI logic, and main entry point
- Type hints used throughout
- No external dependencies required beyond Python standard library

## 8. Acceptance Criteria

The application is complete when:

- [ ] All 5 features work as specified
- [ ] All error messages match specification exactly
- [ ] Title validation (1-200 chars) enforced
- [ ] Description validation (max 1000 chars) enforced
- [ ] Status filtering works (all/complete/pending)
- [ ] Application handles empty task list gracefully
- [ ] Invalid inputs are handled without crashing
- [ ] Application can be started, used, and exited cleanly
- [ ] No persistence layer exists (memory only)
