"""Main entry point for the Todo console application."""

from todo.cli import TodoCLI


def main() -> int:
    """Run the Todo console application.

    Returns:
        Exit code (0 for success)
    """
    cli = TodoCLI()

    while True:
        cli.display_menu()
        choice = cli.get_user_choice()
        should_continue = cli.handle_choice(choice)

        if not should_continue:
            return 0


if __name__ == "__main__":
    exit(main())
