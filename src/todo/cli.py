"""Command-line interface for Todo application."""

from todo.models import Task, TaskStore, ValidationError, validate_title, validate_description


class TodoCLI:
    """Console interface for the Todo application."""

    def __init__(self) -> None:
        """Initialize the CLI with an empty task store."""
        self.store = TaskStore()

    def display_menu(self) -> None:
        """Display the main menu."""
        print("\n=== Todo Console App ===")
        print()
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Toggle Complete")
        print("6. Exit")
        print()

    def get_user_choice(self) -> str:
        """Get the user's menu choice.

        Returns:
            The user's input as a string
        """
        return input("Select an option (1-6): ").strip()

    def handle_choice(self, choice: str) -> bool:
        """Handle the user's menu choice.

        Args:
            choice: The user's menu choice

        Returns:
            True to continue running, False to exit
        """
        if choice == "1":
            self.add_task()
        elif choice == "2":
            self.view_tasks()
        elif choice == "3":
            self.update_task()
        elif choice == "4":
            self.delete_task()
        elif choice == "5":
            self.toggle_complete()
        elif choice == "6":
            print("Goodbye!")
            return False
        else:
            print("Invalid option. Please select a number between 1 and 6.")

        return True

    def add_task(self) -> None:
        """Add a new task."""
        print("\nAdd a new task")

        title = input("Enter task title: ").strip()
        try:
            validate_title(title)
        except ValidationError as e:
            print(f"Error: {e.message}")
            return

        description = input("Enter task description (optional): ").strip()
        try:
            validate_description(description)
        except ValidationError as e:
            print(f"Error: {e.message}")
            return

        task = self.store.add_task(title, description)
        print(f"Task added successfully! ID: {task.id}")

    def view_tasks(self) -> None:
        """Display all tasks."""
        print("\n--- Task List ---")

        if self.store.is_empty():
            print("No tasks found. Add a task to get started.")
            return

        filter_input = input("Filter by status (all/complete/pending, press Enter for all): ").strip().lower()
        status_filter = self._parse_status_filter(filter_input)

        tasks = self.store.get_filtered_tasks(status_filter)

        for task in tasks:
            print(f"[{task.id}] {task.title}")
            description_display = task.description if task.description else "(none)"
            print(f"    Description: {description_display}")
            status = "complete" if task.completed else "pending"
            print(f"    Status: {status}")

        filter_display = status_filter if status_filter else "all"
        print(f"\nShowing {len(tasks)} task(s) (filtered: {filter_display})")

    def update_task(self) -> None:
        """Update an existing task."""
        print("\nUpdate a task")

        if self.store.is_empty():
            print("No tasks found. Add a task to get started.")
            return

        self._display_short_task_list()

        user_input = input("Enter task ID to update: ").strip()
        task_id = self._parse_task_id(user_input)

        if task_id is None:
            print("Error: Invalid ID format. Please enter a number.")
            return

        task = self.store.get_task_by_id(task_id)
        if task is None:
            print(f"Error: Task with ID {task_id} not found.")
            return

        print(f"\nCurrent task:")
        print(f"    Title: {task.title}")
        print(f"    Description: {task.description or '(none)'}")

        new_title = input("\nEnter new title (press Enter to keep current): ").strip()
        if new_title:
            try:
                validate_title(new_title)
            except ValidationError as e:
                print(f"Error: {e.message}")
                return

        new_description = input("Enter new description (optional, press Enter to keep current): ").strip()
        if new_description:
            try:
                validate_description(new_description)
            except ValidationError as e:
                print(f"Error: {e.message}")
                return

        if new_title:
            self.store.update_task(task_id, title=new_title)
        if new_description:
            self.store.update_task(task_id, description=new_description)

        print(f"Task {task_id} updated successfully!")

    def delete_task(self) -> None:
        """Delete a task."""
        print("\nDelete a task")

        if self.store.is_empty():
            print("No tasks found. Add a task to get started.")
            return

        self._display_short_task_list()

        user_input = input("Enter task ID to delete: ").strip()
        task_id = self._parse_task_id(user_input)

        if task_id is None:
            print("Error: Invalid ID format. Please enter a number.")
            return

        task = self.store.get_task_by_id(task_id)
        if task is None:
            print(f"Error: Task with ID {task_id} not found.")
            return

        title = task.title
        self.store.delete_task(task_id)
        print(f'Task "{title}" has been deleted.')

    def toggle_complete(self) -> None:
        """Toggle task completion status."""
        print("\nToggle task completion status")

        if self.store.is_empty():
            print("No tasks found. Add a task to get started.")
            return

        self._display_short_task_list_with_status()

        user_input = input("Enter task ID to toggle completion: ").strip()
        task_id = self._parse_task_id(user_input)

        if task_id is None:
            print("Error: Invalid ID format. Please enter a number.")
            return

        task = self.store.get_task_by_id(task_id)
        if task is None:
            print(f"Error: Task with ID {task_id} not found.")
            return

        self.store.toggle_task_complete(task_id)
        status = "complete" if task.completed else "pending"
        print(f'Task {task_id} "{task.title}" marked as {status}.')

    def _display_short_task_list(self) -> None:
        """Display tasks in short format (ID and title only)."""
        for task in self.store.get_all_tasks():
            print(f"[{task.id}] {task.title}")

    def _display_short_task_list_with_status(self) -> None:
        """Display tasks in short format with status."""
        for task in self.store.get_all_tasks():
            status = "complete" if task.completed else "pending"
            print(f"[{task.id}] {task.title} ({status})")

    def _parse_task_id(self, user_input: str) -> int | None:
        """Parse task ID from user input.

        Args:
            user_input: Raw user input string

        Returns:
            Parsed integer ID, or None if invalid
        """
        try:
            task_id = int(user_input)
            if task_id <= 0:
                return None
            return task_id
        except ValueError:
            return None

    def _parse_status_filter(self, user_input: str) -> str | None:
        """Parse status filter from user input.

        Args:
            user_input: Raw user input string

        Returns:
            Status filter ("complete", "pending") or None for all
        """
        if user_input in ("complete", "pending"):
            return user_input
        return None
