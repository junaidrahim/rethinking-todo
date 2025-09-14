# from vanilla import VanillaTodoApp, Todo
# from generative_experience import GenerativeExperienceTodoApp, Todo
# from generative_logic import GenerativeLogicTodoApp, Todo
from generative_data import GenerativeDataTodoApp, Todo


def main():
    # app = VanillaTodoApp()
    # app = GenerativeExperienceTodoApp()
    # app = GenerativeLogicTodoApp()
    app = GenerativeDataTodoApp()
    while True:
        todo = input("Enter todo title (or 'q' to quit): ")
        if todo.lower() == "q":
            break
        # description = input("Enter todo description: ")
        app.add_todo(todo=todo)
        print("\nCurrent Todos:")
        print(app.print_todos())


if __name__ == "__main__":
    main()
