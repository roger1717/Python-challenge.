import operator

def person_lister(f):
    def inner(people):
        order = sorted(people, key=lambda x: int(x[2]))
        return order 
    return inner

@person_lister