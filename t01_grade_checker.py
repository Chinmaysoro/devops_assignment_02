print("Hey, Enter your score")
score = int(input())

if score >= 90:
    print("Congratulations!!! You have secured 'A' Grade.")
elif score >= 80:
    print("Congratulations!!! You have secured 'B' Grade.")
elif score >= 70:
    print("Congratulations!!! You have secured 'C' Grade.")
elif score >= 60:
    print("Congratulations!!! You have secured 'D' Grade.")
else:
    print("Damn!!! You have secured 'F' Grade.\nTry again.")