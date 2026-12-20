# Studs grade management sys

num = int(input("Enter the number of students "))  # I don't want 0, that literally doesn't make sense
NUM = num

stud_names = []
stud_scores = []

def Stud_Info(names, scores):
    for i in range(0, len(names)):
        if scores[i] < 51:
            print(f"{names[i]} failed")
        elif scores[i] >= 51 and scores[i] < 90:
            print(f"{names[i]} passed")
        else:
            print(f"{names[i]} passed with a very high score")
        


def Avg_Score(n, grades_list):
    s = 0
    for i in grades_list:
        s = s + i
    avg = s / n
    return avg

while num > 0:
    name = input("Enter the name ")
    score = int(input("Enter the score "))
    stud_names.append(name)
    stud_scores.append(score)
    num -= 1

print(Avg_Score(NUM, stud_scores))
Stud_Info(stud_names, stud_scores)        



# Always enter the same number of names and scores












