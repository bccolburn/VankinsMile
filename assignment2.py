'''
    This file contains the template for Assignment2.  For testing it, I will place it
    in a different directory, call the function <max_vankin_miles>, and check its output.
    So, you can add/remove  whatever you want to/from this file.  But, don't change the name
    of the file or the name/signature of the following function.

    Also, I will use <python3> to run this code.
'''

def max_vankin_miles(input_file_path, output_file_path):
    '''
        This function will contain your code.  It wil read from the file <input_file_path>,
        and will write its output to the file <output_file_path>.
    '''
    global g, n, s
    g = []
    

    with open(input_file_path, "r") as file:    # This whole thing is O(n^2)
        n = int(file.readline().strip())
        i = 0
        for line in file:
            g.append(list(map(int, line.strip().split(","))))
            i += 1

    s = []
    for i in range(n): # This whole thing is O(n^2)
        row = []
        for j in range(n):
            row.append(None)
        s.append(row)

    n -= 1
    # print("Board is " + str(n + 1) + "x" + str(n + 1) + " but N is actually " + str(n) + " since arrays start at 0")

    for i in reversed(range(n + 1)): # Time: O(n^2)
            for j in reversed(range(n + 1)):
                VM(i, j)

    # Find the largest value
    output = float('-inf')
    for i in reversed(range(n + 1)): # Time: O(n^2)
            for j in reversed(range(n + 1)):
                output = max(output, s[i][j])
    

    # print("Done! Check answer in output.txt!")
    with open(output_file_path, "w") as file:
        file.write(str(output))

    

def VM(pos_x, pos_y):
    # print("Pos X: " + str(pos_x) + " - " + "Pos Y: " + str(pos_y))
    if (s[pos_x][pos_y] is None):
        if(pos_x == n and pos_y == n):                                                              # Bottom right edge, the score is just the value from grid
            s[pos_x][pos_y] = g[pos_x][pos_y]
        elif pos_x == n:                                                                            # If we are at the right edge, either move down or move off the board, whichever is max
            s[pos_x][pos_y] = max(g[pos_x][pos_y], g[pos_x][pos_y] + VM(pos_x, pos_y + 1))          # Time for these is: O(n^2)
        elif pos_y == n:                                                                            # If we are at the bottom edge, either move right or move off the board, whichever is max
            s[pos_x][pos_y] = max(g[pos_x][pos_y], g[pos_x][pos_y] + VM(pos_x + 1, pos_y))
        else:                                                                                       # If we are at an interior spot, move either right or down, whichever ends up in max
            s[pos_x][pos_y] = g[pos_x][pos_y] + max( VM(pos_x + 1, pos_y), VM(pos_x, pos_y + 1))

    return s[pos_x][pos_y]

'''
    To test your function, you can uncomment the following command with the the input/output
    files paths that you want to read from/write to.  Do NOT forget to comment it out before
    submitting.
'''

# max_vankin_miles('input.txt', 'output.txt')
