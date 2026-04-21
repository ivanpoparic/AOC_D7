## libraries
##-----------------------------------------
#from data import diagram
##from test_data import diagram
#
#
## input handling
##-----------------------------------------
#table=[]
#for row in diagram:
#    new_row=[]
#    for letter in row:
#        new_row.append(letter)
#    table.append(new_row)
#
## functions
##-----------------------------------------
#def is_splitter_below(i,j):
#    # i je red, j je stupac slova čijeg donjeg provjeravamo
#    try:
#        if table[i+1][j]=="^":
#            return True
#    except IndexError:
#        return False
#
#def fill_splitter_neighbours(i,j):
#    try:
#        table[i+1][j-1] = "|"
#    except IndexError:
#        pass
#    try:
#        table[i+1][j+1] = "|"
#    except IndexError:
#        pass
#
#
#
#def fill_single_bellow(i,j):
#    try:
#        table[i+1][j] = "|"
#    except IndexError:
#        pass
#
#
#
#
##******************************************
## BEGIN MAIN
##******************************************
#
## initializing variables
##-----------------------------------------
#nm_of_splits=0
#
#
#for i in range(len(table)):
#    #svaki red
#    for j in range(len(table[i])):
#            #svako slovo
#            if table[i][j]=="|" or table[i][j]=="S":
#                if is_splitter_below(i, j):
#                    nm_of_splits=nm_of_splits+1
#                    fill_splitter_neighbours(i,j)
#                else:
#                    fill_single_bellow(i,j)
#
#for _ in table:
#    print(_)
#
#print(f"nm_of_splits: {nm_of_splits}")
#
## working out
##-----------------------------------------
#"""
#.......S.......
#...............
#.......^.......
#...............
#......^.^......
#...............
#.....^.^.^.....
#...............
#....^.^...^....
#...............
#...^.^...^.^...
#...............
#..^...^.....^..
#...............
#.^.^.^.^.^...^.
#...............
#"""
#
## samo dva reda istovremeno su mi bitna
## prvi red samo prepišem prvi put
## iz reda 1 i 2 iskreiram novi red 2
##zatim iz novog 2 i starog 3 kreiram novi 3...
##potrebne varijable -> gornji_red, konstruirani_red
##konstruiranje reda:
##idemo po pravom redu slovo po slovo
##za svako slovo provjerimo da li je iznad njega crtica
##
#