# Rename the file to main.py 
import colorama
from colorama import Fore,Style
from textblob import TextBlob
# ------------------------------------------------------
# 1) IMPORTS & SETUP
# ------------------------------------------------------
# - Import colorama for colored text
# - Import specific color constants (e.g., Fore, Style)
# - Import textblob for sentiment analysis
# - Initialize colorama for cross-platform color support
colorama.init()
# ------------------------------------------------------
# 2) INITIAL GREETING
# ------------------------------------------------------
# - Print a welcome message using a color (e.g., Fore.CYAN)
# - Include emojis (e.g., '👋', '🕵️') for a fun greeting
print("f{Fore.CYAN}WELCOME TO SENTIMENT SPY {Style.RESET_ALL}")

# ------------------------------------------------------
# 3) USER NAME INPUT
# ------------------------------------------------------
# - Prompt the user for their name
# - Strip extra whitespace
# - If empty, default to "Mystery Agent"
user_name = input(f"{Fore.MAGENTA}IDENTIFY YOURSELF:{Style.RESET_ALL}").strip()
if not user_name:
    user_name = "UNKNOWN"
# ------------------------------------------------------
# 4) CONVERSATION HISTORY
# ------------------------------------------------------
# - Create a structure (e.g., list) to store each user input
#   along with its polarity and sentiment type
# - For example: (user_text, polarity, sentiment_type)
conversation_history = []
print(f"\n{Fore.CYAN}Hello, Agent {user_name}!")
print(f"Type a sentence and I will analyze your sentences with TextBlob and show you the sentiment.")
# ------------------------------------------------------
# 5) INSTRUCTIONS
# ------------------------------------------------------
# - Print instructions to the user describing the available
#   commands (e.g., 'reset', 'history', 'exit')
print(f"Type{Fore.YELLOW}'reset'{Fore.CYAN}, {Fore.YELLOW}'history'{Fore.CYAN}, {Fore.YELLOW}'exit'{Fore.CYAN} to quit.{Style.RESET_ALL}\n")
while True:
    user_input = input(f"{Fore.GREEN}>> {Style.RESET_ALL}").strip()

    if not user_input:
        print(f"{Fore.RED} Please enter text or a valid command. {Style.RESET_ALL}")
        continue
    if user_input.lower() == "exit":
        print(f"\n{Fore.BLUE}DELETING SESSION... GOODBYE AGENT {user_name}! {Style.RESET_ALL}")
        break
    elif user_input.lower() == "reset":
        conversation_history.clear()
        print(f"{Fore.YELLOW} CONVERSTATION HISTORY IS CLEARED{Style.RESET_ALL}")
    elif user_input.lower() == "history":
        if not conversation_history:
            print(f"{Fore.CYAN} NO CONVERSATION HISTORY DETECTED.{Style.RESET_ALL}")
        else:
            print(f"{Fore.CYAN} Conversation History: {Style.RESET_ALL}")
            for idx,(text,polarity, sentiment_type) in enumerate(conversation_history, start=1):
                if sentiment_type == "Positive":
                     color = Fore.GREEN
                     emoji = "😊"
                elif sentiment_type == "Negative":
                    color = Fore.RED
                    emoji = "😢"
                else:
                    color = Fore.YELLOW
                    emoji = "🫤"
                
                print(f"{idx}.{color}{emoji}{text}" f"(Polarity:{polarity:2f}, {sentiment_type}){Style.RESET_ALL}")
        continue
    polarity = TextBlob(user_input).sentiment.polarity
    if polarity > 0.25:
        sentiment_type = "Positive"
        color = Fore.GREEN
        emoji = "😊"
    elif polarity < -0.25:
        sentiment_type = "Negative"
        color = Fore.RED
        emoji = "😢"
    else:
        sentiment_type = "Neutral"
        color = Fore.YELLOW
        emoji = "🫤"
    conversation_history.append((user_input, polarity, sentiment_type))
    print(f"{color}{emoji}{sentiment_type} SENTIMENT DETECTED!" f"(Polarity:{polarity:2f}){Style.RESET_ALL}")
# ------------------------------------------------------
# 6) MAIN INTERACTION LOOP
# ------------------------------------------------------
# - Use a 'while True:' loop to repeatedly prompt the user
# - Read input and strip whitespace
# - If empty, notify the user and continue

#     6.1) 'exit' COMMAND
#         - If user_input.lower() == 'exit':
#           - Print a farewell message
#           - Break out of the loop to end the program

#     6.2) 'reset' COMMAND
#         - Clear the conversation history
#         - Print a message confirming reset

#     6.3) 'history' COMMAND
#         - If no history, print a message indicating so
#         - Otherwise, print each conversation entry
#           - Show text, polarity (formatted), and sentiment type
#           - Use color and emojis based on sentiment
#         - Continue the loop

#     6.4) SENTIMENT ANALYSIS
#         - If the input is not a command, analyze sentiment
#         - Use TextBlob(user_input).sentiment.polarity to get a float
#           between -1.0 and +1.0
#         - Define thresholds:
#             > 0.25 -> Positive
#             < -0.25 -> Negative
#             Otherwise -> Neutral
#         - Assign color and emoji accordingly (e.g., GREEN/😊, RED/😢, YELLOW/😐)
#         - Append the tuple (text, polarity, sentiment_type) to the history
#         - Print a result message showing sentiment type and polarity

# ------------------------------------------------------
# END
# ------------------------------------------------------
# - The program terminates when 'exit' is typed
# - No additional code is shown beyond these comments
