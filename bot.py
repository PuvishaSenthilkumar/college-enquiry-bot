import aiml

# Create Kernel
kernel = aiml.Kernel()

# Load AIML file
kernel.learn("college.aiml")

print("College Enquiry Bot (type 'exit' to quit)\n")

while True:
    user_input = input("You: ")
    
    if user_input.lower() == "exit":
        print("Bot: Thank you! Visit again.")
        break
    
    response = kernel.respond(user_input.upper())
    print("Bot:", response)