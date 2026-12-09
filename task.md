# Engineering Task: Add Task Priorities and Filtering

**Assigned by:** Engineering Lead  
**Role:** Software Engineer  
**Project:** TaskFlow  
**Priority:** Medium  
**Suggested branch:** `feature/task-priorities`

## Business context
Users currently can add, list, complete, and delete tasks. They have asked to
prioritize important work and quickly view tasks that are still open.

## Your assignment
Implement the following changes:

1. Every new task must have a priority: `low`, `medium`, or `high`.
2. If the user does not specify a priority, use `medium`.
3. Reject invalid priority values with a clear `ValueError`.
4. Add a method to filter tasks by priority.
5. Add a method to list only incomplete tasks.
6. Update the command-line application so a user can add a task with a priority
   and view tasks filtered by priority.
7. Add or update unit tests for the new behavior.
8. Update `README.md` with examples of the new commands.

## Acceptance criteria
- Existing add/list/complete/delete behavior continues to work.
- Existing tasks remain compatible; missing priority should behave as `medium`.
- Priority matching is case-insensitive.
- Filtering returns only tasks matching the requested priority.
- Incomplete-task listing excludes completed tasks.
- All tests pass.

## Git workflow requirements
Work as you would on a team:
1. Create a feature branch from `main`.
2. Make the change in small, meaningful commits.
3. Push the feature branch to your Git hosting service.
4. Open a Pull Request with a clear summary and test evidence.
5. Do not commit directly to `main`.

## What to submit
- Your feature branch
- Commit history
- Pull Request link (or a written PR summary if working locally)
- Test output

## Notes
Do not rewrite the whole application. Inspect the existing code first, make a
focused change, and preserve current behavior.
