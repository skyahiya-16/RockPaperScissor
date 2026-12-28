from django.shortcuts import redirect, render
import random

computer_choice = ["Rock","Paper","Scissor"]

user_score = 0
computer_score = 0

def game(request):
    global user_score
    global computer_score
    context = {
    "user_score": user_score,
    "computer_score": computer_score
}
    if request.method == "POST":
        user = request.POST.get("choice")
        computer = random.choice(computer_choice) 
        context={
            "user":f"img/{user}_Left.png",
            "user_image":user,
            "computer":f"img/{computer}_Right.png",
            "computer_image":computer
        } 

        if (user=="Rock" and computer=="Rock") or (user=="Paper" and computer=="Paper") or (user=="Scissor" and computer=="Scissor"):
            context["Result"]="It's A Tie"

        elif user=="Rock" and computer=="Paper":
            context["Result"]="You Lose"
        elif user=="Rock" and computer=="Scissor":
            context["Result"]="You Win"



        elif user=="Paper" and computer=="Scissor":
            context["Result"]="You Lose"
        elif user=="Paper" and computer=="Rock":
            context["Result"]="You Win" 



        elif user=="Scissor" and computer=="Rock":
            context["Result"]="You Lose"
        elif user=="Scissor" and computer=="Paper":
            context["Result"]="You Win" 


        if "Win" in context["Result"]:
            user_score+=1
        elif "Lose" in context["Result"]:
            computer_score+=1

        context["user_score"] = user_score
        context["computer_score"] = computer_score


    return render(request,"game.html",{"context":context})


def restart(request):
    global user_score, computer_score
    if request.method == "POST":
        user_score = 0
        computer_score = 0

    return redirect("game")

       