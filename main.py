# from vanilla import VanillaTodoApp, Todo
# from generative_experience import GenerativeExperienceTodoApp, Todo
from generative_logic import GenerativeLogicTodoApp, Todo


def main():
    # app = VanillaTodoApp()
    # app = GenerativeExperienceTodoApp()
    app = GenerativeLogicTodoApp()
    while True:
        title = input("Enter todo title (or 'q' to quit): ")
        if title.lower() == "q":
            break
        description = input("Enter todo description: ")
        app.add_todo(Todo(title=title, description=description))
        print("\nCurrent Todos:")
        print(app.print_todos())
        print()


if __name__ == "__main__":
    main()
