# main.py

from ui import ask_question, show_response
from magic_ball import get_response

def main():
    print("🔮 Welcome to the Magic 8 Ball!")
    while True:
        question = ask_question()
        if question.lower() in ['quit', 'exit']:
            print("Goodbye! 🖖")
            break
        elif question.strip() == "":
            print("You need to ask something!")
        else:
            response = get_response()
            show_response(response)

if __name__ == "__main__":
    main()
