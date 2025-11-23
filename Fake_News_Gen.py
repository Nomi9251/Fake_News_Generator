import random
from fpdf import FPDF

subjects = {'sports': [ "Babar Azam", "Fakher zaman", 
 "Virat Kholi" ],

 "politics":['A Lahori boy', 'A group of people','Imran Khan', 'Nawaz Sharif', "Maryam Nawaz" ],

 "celebrity": ['Saba Qammar', 'Fahad Mustafa',"Humayun Saeed", ]}


actions = ['Laughing', 'Hugging', "Running", 'Dances with', 'Selling', 'Cheating in Exam', 'Cutting']

places = ['Lahore Mall', 'at Bus terminal', "Street", 'Coffee shop', 'Park', 'Ground', 'Gym', 'A ganga ghat']

new_history = []

print('---WELCOME TO THE FAKE NEWS GENERATOR---')
subject = random.choice(subjects['politics'])
action = random.choice(actions)
place = random.choice(places)


headline = f' BREAKING NEWS: {subject} {action} {place}. '
print('\n' + headline)
new_history.append(headline)

while True:
    
    generate_again = input('Do you want to continue(yes/no): ').strip().lower()
    if generate_again == 'yes':
        category = input("In what category you want Headline(politics/sports/celebrity): ").strip().lower()
        
        if category in subjects:
            subject = random.choice(subjects[category])
            action = random.choice(actions)
            place = random.choice(places)


            headline = f' BREAKING NEWS: {subject} {action} {place}. '
            print('\n' + headline)
            new_history.append(headline)
        else:
            print("❌ Invalid category! Please choose politics, sports, or celebrity.")
    elif generate_again == 'no':
        print("\nStopping generator...")

        if len(new_history) > 0:
                save_ask = input("Do you want to save the record in pdf file: ")
                
                if save_ask == 'yes':
                    pdf = FPDF()
                    pdf.add_page()
                    pdf.set_font('Arial', size=12)

                    # Set Title
                    pdf.set_font("Arial", style='B', size=16)
                    pdf.cell(200, 10, txt='Fake News Report',ln=1, align='C')
                    pdf.ln(10)

                    # C. Write the headlines from our list
                    pdf.set_font("Arial", size=12)

                    for i, news in enumerate(new_history, 1):
                        # cell arguments: width, height, text, new_line, align
                        pdf.cell(0, 10, txt=f"{i}. {news}", ln=1, align='L')

                    # Save pdf file
                    filename = 'My_Fake_News.pdf'
                    pdf.output(filename)
                    print(f"✅ Successfully saved to {filename}")

                else:
                    print("Values not saved.")

        print("Goodbye!")
        break
    
    else:
        print("Please type 'yes' or 'no'.") 

            
          