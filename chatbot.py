from responses import *

print("🤖 ==========================================")
print("        Welcome to GorayaBot")
print("==========================================")
print()
print("Hello! I'm GorayaBot.")
print()
print("I'm your personal AI assistant.")
print()
print("I can answer questions about:")
print("• Abdul Raheem Goraya")
print("• Education")
print("• Skills")
print("• Projects")
print("• Internships")
print("• Career Goals")
print()
print("I was built by Abdul Raheem Goraya")
print("during his AI Engineering Internship")
print("at Decode Labs.")
print()
print('Type "help" to see available commands.')
print('Type "bye" anytime to exit.')
print("==========================================")

while True:
    user_input = input("\nYou: ").strip().lower()

    if user_input in EXIT_COMMANDS:
        print("GorayaBot: Goodbye! Thanks for talking to me.")
        break

    elif user_input in GREETINGS:
        print("GorayaBot: Hello! How can I help you today?")

    elif user_input == "help":
        print(HELP_TEXT)

    elif user_input in ["who are you", "what are you", "your name"]:
        print(BOT_INTRO)

    elif user_input in ["who made you", "who created you", "who developed you", "creator", "developer"]:
        print(CREATOR)

    elif user_input in ["who is abdul", "tell me about abdul", "about abdul", "introduce abdul"]:
        print(ABOUT_ABDUL)

    elif user_input in ["education", "study", "university", "college", "giki"]:
        print(EDUCATION)

    elif user_input in ["skills", "technical skills", "technologies"]:
        print(SKILLS)

    elif user_input in ["projects", "portfolio", "work"]:
        print(PROJECTS)

    elif user_input in ["internships", "experience", "roles"]:
        print(INTERNSHIPS)

    elif user_input in ["leadership", "positions", "aiaa"]:
        print(LEADERSHIP)

    elif user_input in ["career goals", "goals", "future", "aim"]:
        print(CAREER_GOALS)

    elif user_input in ["contact", "email", "linkedin", "github"]:
        print(CONTACT)
    
    elif user_input in ["certifications", "certificates", "programs", "jpmorgan", "mckinsey"]:
        print(CERTIFICATIONS)

    else:
        print('GorayaBot: Sorry, I do not understand that yet. Type "help" to see available commands.')