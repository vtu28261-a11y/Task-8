def squares():
    for i in range(5):
        yield i**2
sqr_gen=squares()
for square in sqr_gen:
    print(square)
