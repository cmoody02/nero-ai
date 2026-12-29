w=1
x=2
answer=6

for step in range(20):
    guess=x*w
    error=answer-guess
    print("w:",round(w,2)," guess:",round(guess,2)," error:",round(error,2))
    w=w+0.1*error
