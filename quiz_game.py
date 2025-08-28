print("Welcome to my computer quiz!.")

playing=input("Do you want to play?")
print(playing)
score=0
if playing.lower()!="yes":
    quit()

print("Okay! Lets Play: ")
answer=input("What does AWS stand for? ")
if answer.lower()=="amazon web services":
    print('Correct!')
    score+=1
else:
    print("Incorrect!")
answer=input("Which AWS service reduces network latency? ")
if answer.lower()=="amazon cloud front":
    print('Correct!')
    score+=1
else:
    print("Incorrect!")
answer=input("What kind of database is AWS DynamoDB? ")
if answer.lower()=="nosql database":
    print('Correct!')
    score+=1
else:
    print("Incorrect!")
answer=input("AWS regions is part of the AWS global infrasrtucture? ")
if answer.lower()=="true":
    print('Correct!')
    score+=1
else:
    print("Incorrect!")
answer=input("Which amazon S3 storage class has the lowest cost? ")
if answer.lower()=="s3 glacier deep archive":
    print('Correct!')
    score+=1
else:
    print("Incorrect!")
answer=input("What is AWS EFS? ")
if answer.lower()=="elastic file system":
    print('Correct!')
    score+=1
else:
    print("Incorrect!")
    print("You got " +str(score)+ " questions correct!")


