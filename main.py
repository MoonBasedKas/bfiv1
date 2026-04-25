import sys

def main():
    if l
    i = 0
    tape = [0]
    tp = 0
    if len(sys.argv) > 1:
        fp = open(sys.argv[1])
        s = fp.read()
        fp.close
    else:
        s = input("Enter a command: ")
    temp = None

    while(i < len(s)):
        
        match s[i]:
            case '<': # Move backward
                if(tp == 0):
                    tape.insert(0, 0)
                else:
                    tp -= 1
            case '>': # Move forward
                tp += 1
                if(tp == len(tape)):
                    tape.append(0)
            case '+': #inc
                tape[tp] += 1
                tape[tp] %= 256
            case '-': #dec
                tape[tp] -= 1
                if tape[tp] < 0:
                    tape[tp] = 255
            case '.': #print
                print(char(tape[tp]))
            case ',': # input
                temp = input()
                tape[tp] = int (temp)
            case '[': # loop start
                if(tape[tp] == 0):
                    i = forward(s, i)
            case ']': # loop end
                if(tape[tp] != 0):
                    i = backward(s, i)
            case _:
                pass

        i += 1

    return


def forward(s, i):
    """
    Moves the loop foward to skip it
    """
    ops = 0
    temp = i + 1
    while(temp < len(s)):
        if(s[temp] == "["):
            ops += 1
        elif(s[temp] == "]"):
            if(ops == 0): 
                return temp
            else:
                ops -= 1
        temp += 1
    return temp

def backward(s, i):
    """
    Moves the loop backwards to repeat
    """
    ops = 0
    temp = i - 1
    while temp > -1:
        if(s[temp] == "]"):
            ops += 1
        elif(s[temp] == "["):
            if(ops == 0): 
                return temp
            else: 
                ops -= 1
        temp -= 1
    return temp

if __name__ == "__main__":
    main()
