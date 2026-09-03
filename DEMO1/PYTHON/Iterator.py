for i in range(1, 6):
    print(i)

# Itreators are accessed one at a time! iter(object that is iterable to iterator) and next(access the elements one at a time)
numbers = [10, 20, 30, 40, 50]
itr = iter(numbers)
print(itr) # address of list
try:
    print(next(itr)) #10
    print(next(itr)) #20
    print(next(itr)) #30
    print(next(itr)) #40
    print(next(itr)) #50
    print(next(itr))
except:
    print("Stop Iteration as there is no futher elements")
    
class MyMarks:
    def __init__(self, max_marks):
        self.current = 1
        self.max_marks = max_marks

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= self.max_marks:
            value = self.current
            self.current += 1
            return value
        else:
            raise StopIteration

marks = MyMarks(3)
for n in marks:
    print(n)
