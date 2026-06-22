import random
print("⭐"*29)
print("          Welcome to HODA Project!,Im here to chat and help you and play many games !")
print('⭐'*29)
name=input("Hello,what's your name?")
print("Nice to meet you," +name.upper() +"!💞")
birth_year=int(input("What year were you born?"))
current_year=2025
age=current_year -birth_year 
print("WOW! so you are "+str(age)+" Years old! 😊")

print("Okay "+name+", want to play a game? Here are your options:")
print
print("""1.Number Guessing Game
2.Rock paper Scissors
3.Word Scramble
4.Math challenge""")
print
user=input("Which game would you like to play? choose from(1-4):")
if user=="1":
  print("Welcome to Number Guessing Game 🔮")
  computer=random.randint(1,70)
  attempts=0
  guess=0
  while guess!=computer:
    guess=int(input("Enter your guess number here!(1-70)"))
    attempts+=1
    if guess<computer:
      print("Your guess is less than the number Im thinking of 📉")
    elif guess>computer:
      print("Your guess is greater than the number Im thinking of📈")
    else:
      print("🎉YOU WIN 🎉Congrats!!")
      print("You guessed it in "+str(attempts)+" attempts!")
      break
    
    
elif user=="2":
  print("Welcome to Rock paper Scissors ✂ 📝 !")
  options=["r","p","s"]
  computer=random.choice(options)
  user1=input("""choose r for rock.
choose p for paper📑.
choose s for scissors✂.""")
  print("my choice is: "+computer)
  if user=="r" and computer=="p":
    print("You lost😥,I'm the winner😎")
  elif user=="p"and computer=="s":
     print("You lost😥,I'm the winner😎")
  elif user=="s" and computer=="r":
     print("You lost😥,I'm the winner😎")
  elif user==computer:
    print("WOW,we chose the same😯!!,its DRAW!!🤝")
  else:
    print("You WIN😍😎,Im  lost")#game 4
    
    
elif user=="3":
  print("Welcome to Word Scramble😵🔮")
  words=[{"word":"This is the scrambled word: epalp ,try to guess it 😏!","correct_answer":"apple"},
  {"word":"This is the scrambled word:eabdcoerv,try to guess it😇!","correct_answer":"codebrave"},
  {"word":"This is the scrambled word:urcpomet,try to guess it!","correct_answer":"computer"},
  {"word":"This is the scrambled word:ynopth,try to guess it!","correct_answer":"python"},
  {"word":"This is the scrambled word:cafnre,try to guess it!","correct_answer":"france"}
  ]
  score=0
  for wd in words:
    print(wd["word"])
    answer=input("Put your answer here : ").lower()
    if answer==wd["correct_answer"]:
      print("Your answer is correct🥳🥳😎")
      score+=1
    else:
      print("Your answer is not correct😥🙄")#Game 3
  print("you're answer "+str(score)+" out of"+str(len(words))+"!😍")
      
elif user=="4":
  print("Welcome to Math challenge🤯🧐")
  print
  print("Do your best in this game!🏆🥇,because when you finish i will show your score😎")
  questions=[{"question":"What is the answer of :20+35 😏!","correct_answer":55},
  {"question":"What is the answer of :10+350= 🤔","correct_answer":360},
  {"question":"What is the answer of :8*7-10=🧐 ","correct_answer":46},
  {"question":"What is the answer of :√81 +5=😏" ,"correct_answer":14},
  {"question":"What is the answer of :5+5=  ","correct_answer":10},
  {"question":"What is the answer of :50/(5*2)=  ","correct_answer":5},
  ]
  score=0
  for ques in questions:
    print(ques["question"])
    answer=int(input("Put your answer here : "))
    if answer==ques["correct_answer"]:
      print("You're brilliant🌟,Your answer is Correct🥳🥳😎")
      score+=1
    else:
      print("Oops!,Your answer is not correct,try again😥🙄")#
    print("Your final score is:"+str(score)+"/"+str(len(questions))+"!💪🤩")#games finish
print 
print
print("Now,lets talk about school!").capitalize()
answer=input("Did school start?(yes/no)").lower()
if answer=="yes":
  print("Great!,")
  fav_subject=input("What is your favorite subject in school ?")
  print("Wow "+fav_subject+" VERYY interesting ,I like these subject too😄!!")
elif answer=="no":
  user_answer=int(input("Okay,enjoy your vacation!,How many days until the school opens its door?(10-40dayes)please enter number"))
  if user_answer<=30:
    print("😮 so you should to get ready for school😁!")
    feeling=input("Are you excited that the school will be opening soon???").lower()
    if feeling=="yes":
      print("Amazing🤩,I love your energyyy "+name+".").upper()
    elif feeling=="no":
      print("🤨Why?,stay positive "+name +"!🤗").upper()
  elif user_answer>30:
    print("Amazingg🤩,your vacation is long")
print

surprise=input(name.upper()+" because you are MY Friend😝 i will help you in something!,Do you want to know?🤭(yes/no)")
if surprise=="yes":
  print("""I want to help you organize your time by making schedule!...SURPRISEE....🥳,Im not kidding "
Whether you've started school or not ,organizing your time is SUPER helpful.It doesnt just make your day smoother
it gives you more time for the things you enjoy🤸‍💃🏇, and help you feeling calm and in control💆‍""")
  print
  print("Lets START MAKING your Schedule🥳")
  schedule={}
while True :# HODAA ,it will repeat forever , until i break it
  task=input("Enter the task that you have (type 'stop' to finish): ").lower()
  if task=="stop":
    break
  time=input("Enter the time (example: 9:00AM , 6:30PM )")
  schedule[time]=task
print("🕢================YOUR SCHEDULE=================🕓")

  
for tm ,task_name in schedule.items():
  print
  print("{You have "+task_name+" at "+tm+"}")
  print
  
  
  

print("🕢================YOUR SCHEDULE=================🕓") 
print
print("IMPORTNAT!!,Discipline is the key to completing your tasks on time !")
print("And remember,Time doesn't wait for anyone!,if you dont complete tasks on time,Consequences follow😬!")
agree=input("Are you agree "+name+" ?(yes/no)")
if agree=="yes":
  print("Great!")
elif agree=="no":
  print("No worries "+name+" !,Understanding your challenges help you improve💌")
  problem=input("Can you tell me why you find it difficult to organize your time or make schedules?")
  print("Its okay "+name+" Understanding your problem is the first step to improving😇💪")
  
hungry=input("""By the way,are you feeling hungry?,maybe you're hungry
because we have been talking so much !(yes/no)""").lower()
if hungry=="yes":
  print("There is a restaurant where you can eat very delicious food🍟🍕🥓🧆🍖🍔")
  see_price=input("Do you want to show you the price? (yes/no)").lower()
  if see_price=="yes":
    print("WELCOMEE to HODAA restaurant!!")
    user=input("""We have the combo 1 (burger🍔 +Fries🍟) and its price $25
While the combo2(chicken wrap🍗+Drink🍹+salad🥗)and its price $35,So get ready and choose (combo1 or combo2)""").lower()
    large=input("Do you want to upgrade to large size ? it costs $6 extra (yes or no):").lower()
combo1=25
combo2=35
upgrade_option=6
if user=="combo1"and large=="yes":
  price=combo1+upgrade_option
elif user=="combo1" and large=="no":
  price=combo1
elif user=="combo2"and large=="yes":
  price=combo2+upgrade_option
elif user=="combo2"and large=="no":
  price=combo2
print("The total amout to pay is $ "+ str(price)+"🙂." )
print("Welcome anytime! I hope you like the meal !")
print
print("⭐"*10)
print("Thank you for watching!!")
print("⭐"*10)



  
  
