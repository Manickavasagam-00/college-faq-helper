GOAL=6
def free_hours(day):
    """The agent's tool:look up a timetable."""
    timetable={"Mon":1,"Tue":0,"Wed":2,"Thu":1,"Fri":0,"Sat":3}
    return timetable[day]
plan={}
remaining=GOAL
for day in["Mon","Tue","Wed","Thu","Fri","Sat"]:
    if remaining==0:
        break
    free=free_hours(day)
    use=min(free,remaining,2)
    if use:
        plan[day]=use
        remaining-=use
    print(f"{day}:free {free}h,planned {use}h,still needed {remaining}h")
print("Plan:",plan)
print("Check:","goal met" if remaining==0 else "goal NOT met")
if input("Save this plan?(yes/no)").strip().lower()=="yes":
    with open("study_plan.txt","w",encoding="utf-8") as file:
        file.write(str(plan))
    print("Saved to study_plan.txt")
else:
    print("Nothing saved.The person decides.")