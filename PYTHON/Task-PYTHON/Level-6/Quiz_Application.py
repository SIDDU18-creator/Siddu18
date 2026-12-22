score=0
questions=[
("1. What is the capital of India?","delhi"),
("2. How many days are in a week?","7"),
("3. What is 5+5?","10"),
("4. Which team won the IPL title at 2025 and 2026?","RCB"),
("5. How many months are in a year?","12"),
("6. What is the largest ocean?","pacific"),
("7. What is 10*2?","20"),
("8. Which language is used for AI?","python"),
("9. How many sides does a triangle have?","3"),
("10. What is the opposite of hot?","cold")
]
for q,ans in questions:
 user=input(q+" ")
 if user.strip().lower()==ans:
  print("Correct!")
  score+=1
 else:
  print("Wrong! Correct answer:",ans)
print("\nFinal Score:",score,"/ 10")
print("Percentage:",score*10,"%")