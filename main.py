from groq_utility import generate_response

def get_essay_details():
    print("\n Weclome to AI Essay Writing ASssistant!")
    topic = input("Enter the topic of your essay: ").strip()
    essay_type = input("Enter the type of essay (e.g., argumentative, descriptive): ").strip()
    lengths = input("Enter the desired length of the essay (e.g., 500 words): ").strip()
    target_audience = input("Enter the target audience for the essay: (Eg. High School Students)").strip()
    return {"topic": topic, "essay_type": essay_type, "lengths": lengths, "target_audience": target_audience}

def generate_essay_content(details):
    try:
        temp = float(input("Enter the temperature for essay generation (0.0 to 1.0, higher values produce more creative output): ").strip())
        if not (0.0 <= temp <= 1.0):
            raise ValueError("Temperature must be between 0.0 and 1.0.")
    except ValueError as e:
        print(f"Invalid temperature. {e} Using default value of 0.7.")
        temp = 0.7
    intro = generate_response(f"Write an introduction for an {details['essay_type']} essay on the topic '{details['topic']}' targeting {details['target_audience']}.", temperature=temp)
    print("======== INTRODUCTION ========")
    print(intro)

    print(" \n Would you like to generate the body as full draft or step by step? (Enter '1 for full' or ' 2 for step')")
    choice = input("> ").strip()

    if choice == '1':
        body = generate_response(f"Write the body of an {details['essay_type']} essay on the topic '{details['topic']}' targeting {details['target_audience']}. The essay should be approximately {details['lengths']} long.", temperature=temp)
        print("======== BODY ========")
        print(body)
    elif choice == '2':
        step_p = f"Write step by step body arguments for an essay on the topic '{details['topic']}' targeting {details['target_audience']}. The essay should be approximately {details['lengths']} long."
        body_step = generate_response(step_p, temperature=temp)
        print("======== BODY (Step-by-Step) ========")
        print(body_step)

    conclusion = generate_response(f"Write a conclusion for an {details['essay_type']} essay on the topic '{details['topic']}' targeting {details['target_audience']}.", temperature=temp)
    print("======== CONCLUSION ========")
    print(conclusion)

def feedback():
        try:
            rating = int(input("Please rate the generated essay (1-5): ").strip())
            if rating < 1 or rating > 5:
                raise ValueError("Rating must be between 1 and 5.")
        except ValueError as e:
            print(f"Invalid rating. {e} Please try again.")
            feedback()
        
        if 1 <= rating <= 5:
            comments = input("Please provide any additional comments or suggestions for improvement: ").strip()
            print("Thank you for your feedback! We will use it to improve our essay generation.")
    
def run_activty():
        print("\n Welcome to the AI Essay Writing Assistant!")
        details = get_essay_details()
        if not all(details.values()):
            print("All fields are required. Please try again.")
            return
        generate_essay_content(details)
        feedback()

if __name__ == "__main__":
    run_activty()
