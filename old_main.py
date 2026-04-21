"""
# libraries
#-----------------------------------------
#from data import diagram
from test_data import diagram


# input handling
#-----------------------------------------
table=[]
for row in diagram:
    new_row=[]
    for letter in row:
        new_row.append(letter)
    table.append(new_row)

# functions
#-----------------------------------------
def is_splitter_below(i,j):
    # i je red, j je stupac slova čijeg donjeg provjeravamo
    try:
        if table[i+1][j]=="^":
            return True
    except IndexError:
        return False

def is_end_below(i,j):
    # i je red, j je stupac slova čijeg donjeg provjeravamo
    if i==len(table)-1:
        return True
    return False

def is_split_left_below(i,j):
    # i je red, j je stupac slova čijeg donjeg provjeravamo
    try:
        if table[i+1][j]=="^":
            return True
    except IndexError:
        return False
def is_split_right_below(i,j):
    # i je red, j je stupac slova čijeg donjeg provjeravamo
    try:
        if table[i+1][j]==">":
            return True
    except IndexError:
        return False

def is_stopper_below(i,j):
    # i je red, j je stupac slova čijeg donjeg provjeravamo
    try:
        if table[i+1][j]=="@":
            return True
    except IndexError:
        return False

def fill_splitter_neighbours(i,j):
    try:
        table[i+1][j-1] = "|"
    except IndexError:
        pass
    try:
        table[i+1][j+1] = "|"
    except IndexError:
        pass

def fill_splitter_left(i,j):
    try:
        table[i+1][j-1] = "|"
    except IndexError:
        pass

def fill_splitter_right(i,j):
    try:
        table[i+1][j+1] = "|"
    except IndexError:
        pass

def fill_single_bellow(i,j):
    try:
        table[i+1][j] = "|"
    except IndexError:
        pass

def change_last_splitter(coords):
    global last_splitter
    global table
    table[coords[0]][coords[1]]=">"
    print(f"Zamijenjeno u desni")
    for splitter in last_splitter:
        if splitter[0] > coords[0]:
            table[splitter[0]][splitter[1]]="^"
            print(f"Vraćeno u lijevi")



#******************************************
# BEGIN MAIN
#******************************************

# initializing variables
#-----------------------------------------
nm_of_splits=0
last_splitter=[]
splitter_coords=[]
non_stopper_splitter_exist = True

while non_stopper_splitter_exist:
    #last_splitter = []
    for i in range(len(table)):
        #svaki red
        for j in range(len(table[i])):
                #svako slovo
                if is_end_below(i, j):
                    print("Reached last row")
                    print(f"Last splitter was on: {last_splitter}")
                    if last_splitter!=[]:
                        change_last_splitter(last_splitter[-1])
                    for _ in table:
                        print(_)
                    nm_of_splits += 1
                    print(f"Current nm of splits:{nm_of_splits}")
                    break
                else:
                    if table[i][j]=="|" or table[i][j]=="S":
                        if is_split_left_below(i, j):
                            fill_splitter_left(i,j)
                            splitter_coords.append(i+1)
                            splitter_coords.append(j)
                            if splitter_coords not in last_splitter:
                                last_splitter.append(splitter_coords)
                                print(f"{splitter_coords} je dodan u listu")
                            splitter_coords = []
                            print(last_splitter)

                        elif is_split_right_below(i, j):
                            fill_splitter_right(i,j)
                        else:
                            fill_single_bellow(i,j)
    #if last_splitter==[]:
    if nm_of_splits>45:
        non_stopper_splitter_exist = False

print(f"nm_of_splits: {nm_of_splits}")
"""
"""
# libraries
#-----------------------------------------
#from data import diagram
from test_data import diagram


# input handling
#-----------------------------------------
main_table=[]
for row in diagram:
    new_row=[]
    for letter in row:
        new_row.append(letter)
    main_table.append(new_row)

list_of_tables=[]
list_of_tables.append(main_table)

# functions
#-----------------------------------------
def is_left_splitter_below(i,j):
    # i je red, j je stupac slova čijeg donjeg provjeravamo
    try:
        if table[i+1][j]=="<":
            return True
    except IndexError:
        return False
def is_right_splitter_below(i,j):
    # i je red, j je stupac slova čijeg donjeg provjeravamo
    try:
        if table[i+1][j]==">":
            return True
    except IndexError:
        return False

def is_end_below(i,j):
    # i je red, j je stupac slova čijeg donjeg provjeravamo
    if i==len(table)-1:
        return True
    return False

def fill_splitter_left(i,j):
    try:
        table[i+1][j-1] = "|"
    except IndexError:
        pass

def fill_splitter_right(i,j):
    try:
        table[i+1][j+1] = "|"
    except IndexError:
        pass

def fill_single_bellow(i,j):
    try:
        table[i+1][j] = "|"
    except IndexError:
        pass
def change_splitter(matrix,i,j):
    matrix[i][j] = ">"

#******************************************
# BEGIN MAIN
#******************************************

# initializing variables
#-----------------------------------------
nm_of_splits=0
for table in list_of_tables:
    #svaka od mogućih tablica
    new_table=[]
    for i in range(len(table)):
        #svaki red
        for j in range(len(table[i])):
            #svako slovo
            if is_end_below(i, j):
                print("Reached last row")
                for _ in table:
                    print(_)
                nm_of_splits += 1
                print(f"Current nm of splits:{nm_of_splits}")
                break
            else:
                if table[i][j] == "|" or table[i][j] == "S":
                    if is_left_splitter_below(i,j):
                        fill_splitter_left(i, j)
                        new_table=main_table
                        change_splitter(new_table,i+1,j)
                        list_of_tables.append(new_table)
                    elif is_right_splitter_below(i, j):
                        fill_splitter_right(i, j)
                    else:
                        fill_single_bellow(i, j)

print(f"nm_of_splits: {len(list_of_tables)}")
"""