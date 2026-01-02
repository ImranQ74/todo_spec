"""Data model for Todo application."""


class ValidationError(Exception):
    """Raised when task validation fails."""

    def __init__(self, message: str) -> None:
        """Initialize validation error with message."""
        self.message = message
        super().__init__(message)


def validate_title(title: str) -> None:
    """
    Validate a task title.

    Args:
        title: The title to validate

    Raises:
        ValidationError: If title is invalid
    """
    if not title or not title.strip():
        raise ValidationError("Title cannot be empty. Please try again.")
    if len(title) > 200:
        raise ValidationError("Title must be 200 characters or less. Please try again.")


def validate_description(description: str) -> None:
    """
    Validate a task description.

    Args:
        description: The description to validate

    Raises:
        ValidationError: If description is invalid
    """
    if len(description) > 1000:
        raise ValidationError("Description must be 1000 characters or less. Please try again.")


class Task:
    """Represents a single task in the Todo application."""

    def __init__(self, task_id: int, title: str, description: str = "") -> None:
        """
        Initialize a new Task.

        Args:
            task_id: Unique identifier for the task
            title: Short task title (required)
            description: Optional task details
        """
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = False

    def __repr__(self) -> str:
        return f"Task(id={self.id}, title='{self.title}', completed={self.completed})"


class TaskStore:
    """In-memory storage for tasks."""

    def __init__(self) -> None:
        """Initialize an empty task store."""
        self._tasks: list[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the store.

        Args:
            title: Task title (required)
            description: Optional task description

        Returns:
            The newly created Task object
        """
        task = Task(self._next_id, title, description)
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_all_tasks(self) -> list[Task]:
        """
        Get all tasks in the store.

        Returns:
            List of all tasks
        """
        return self._tasks.copy()

    def get_filtered_tasks(self, status: str | None = None) -> list[Task]:
        """
        Get tasks filtered by completion status.

        Args:
            status: Filter by "complete", "pending", or None for all

        Returns:
            Filtered list of tasks
        """
        if status is None or status == "all":
            return self.get_all_tasks()

        filtered = []
        for task in self._tasks:
            if status == "complete" and task.completed:
                filtered.append(task)
            elif status == "pending" and not task.completed:
                filtered.append(task)
        return filtered

    def get_task_by_id(self, task_id: int) -> Task | None:
        """
        Find a task by its ID.

        Args:
            task_id: The task ID to search for

        Returns:
            The Task if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: str | None = None,
                   description: str | None = None) -> Task | None:
        """
        Update an existing task.

        Args:
            task_id: ID of the task to update
            title: New title (or None to keep current)
            description: New description (or None to keep current)

        Returns:
            The updated Task if found, None otherwise
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return None

        if title is not None:
            task.title = title
        if description is not None:
            task.description = description

        return task

    def delete_task(self, task_id: int) -> Task | None:
        """
        Delete a task from the store.

        Args:
            task_id: ID of the task to delete

        Returns:
            The deleted Task if found, None otherwise
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return None

        self._tasks.remove(task)
        return task

    def toggle_task_complete(self, task_id: int) -> Task | None:
        """
        Toggle the completion status of a task.

        Args:
            task_id: ID of the task to toggle

        Returns:
            The updated Task if found, None otherwise
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return None

        task.completed = not task.completed
        return task

    def is_empty(self) -> bool:
        """
        Check if the store has any tasks.

        Returns:
            True if no tasks exist, False otherwise
        """
        return len(self._tasks) == 0

    def task_count(self) -> int:
        """
        Get the total number of tasks.

        Returns:
            Number of tasks in the store
        """
        return len(self._tasks)
