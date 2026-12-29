w=1
b=0
examples=[(1,5),(2,7),(3,9)]

for step in range(1000):
    for x, answer in examples:
        guess=x*w+b
        error=answer-guess
        w=w+.05*error*x
        b=b+.05*error

print("w:",round(w,2)," b:",round(b,2))
print("10 gives", round(10 * w + b, 2))
