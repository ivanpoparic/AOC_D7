# libraries
#-----------------------------------------
from data import diagram
#from test_data import diagram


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

def find_start(table):
    for i in range(len(table)):
        #svaki red
        for j in range(len(table[i])):
            if table[i][j] == "S":
                return j

def move_down(i, j):
  global table
  global nm_of_splits
  if i==len(table)-1:
      pass
  elif table[i+1][j]==".":
      table[i+1][j]="|"
      move_down(i + 1, j)
  elif table[i+1][j]=="^":
      try:
          table[i+1][j-1] = "|"
          move_down(i + 1, j - 1)
      except IndexError:
          pass
      try:
          table[i+1][j+1] = "|"
          move_down(i + 1, j + 1)
      except IndexError:
          pass

def count_up(i, j):
    temp_score=0
    global table
    try:
        if table[i][j-1]=="^":
        #check left neighbour
            temp_score+=int(table[i-1][j-1])
    except IndexError:
        pass
    try:
        if table[i][j+1]=="^":
        #check right neighbour
            temp_score+=int(table[i-1][j+1])
    except IndexError:
        pass
    try:
        if table[i-1][j]!="." and table[i-1][j]!=0:
        #check if number above
           temp_score+=int(table[i-1][j])
    except IndexError:
        pass

    return temp_score






#******************************************
# BEGIN MAIN
#******************************************

# initializing variables
#-----------------------------------------
nm_of_routes_total=0


coords=find_start(table)
move_down(0, coords)


for i in range(len(table)):
    for j in range(len(table[i])):
       if table[i][j]=="|":
           table[i][j]=count_up(i, j)
       elif table[i][j]==".":
           table[i][j]=0
       elif table[i][j]=="S":
           table[i][j]=1
    for _ in table:
        print(_)

for number in table[len(table)-1]:
    nm_of_routes_total+=number

print(f"Number of routes total: {nm_of_routes_total}")