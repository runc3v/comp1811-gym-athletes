#########################################################
# COMP1811 CW1 - Gym athlete management
# University of Greenwich, group coursework
##########################################################

from dataclasses import dataclass

# We have to deal with
# basic data-types, loops, procedures,
# I/O , structs (@dataclass), assertions.
#
#


#1
# topic: structs defining data types
@dataclass
class Athlete:
    name: str
    weight: int
    num_sessions: int
    training_plan: str

#2
# topic: dictionaries Collection Data Types.
fees = {
        "beginner": 25,
        "intermediate": 30,
        "elite": 35
}

#3
# I/O(tuple(Atheltes))
# Pre: Existent path
# topic: I/O , str prefeniend functions.
def io_ld_athletes(path: str):
    
    fd = open(path, "r")
    athletes = ()
    line = fd.readline()
    
    while line != '':
        parts = line.strip().split(',')
        athlete = Athlete(parts[0], int(parts[1]), int(parts[2]), parts[3])
        athletes = athletes + (athlete,)
        line = fd.readline()
    fd.close()   
    
    return athletes

#4
# Topic: while (maximum algorithm)
# Pre  : Non empty tuple
# Post : Maximum athlete
def heaviest_athlete(aa):
    candidate = aa[0]
    i = 1
    
    while i < len(aa):
        if candidate.weight < aa[i].weight:
            candidate = aa[i]
        i = i + 1
        
    return candidate

#5
# topics : loops,I/O,
# computation(expressions), formatted strings.

def io_audit(aa: tuple):
    row_header = f"{'Name':^15} | {'weight':^10} | {'session':^10} | {'training':^15} | {'fee':^10} | {'Amount due':^15}"
    print(row_header)
    total = 0

    for a in aa:
        fee = fees[a.training_plan]
        amount = fee * a.num_sessions
        print(f"{a.name:^15} | {a.weight:^10} | {a.num_sessions:^10} | {a.training_plan:^15} | {fee:^10} | {amount:^15}")
        total = total + amount
    print(f"Total audit: {total}")
    
    return
        
#6
# Topic: while (linear search algorithm)
# Post : Maybe(Athlete)
def find_athlete(aa: tuple, name):
    result = None
    i = 0
    
    while i < len(aa) and result is None:
        if aa[i].name == name:
            result = aa[i]
        i = i + 1
            
    return result 

#7
# for and filter
# Topic for and complex expresion
def fltr_athletes(aa: tuple, trn_plan: str, sessions : int):
    res = ()
    for a in aa:
        if trn_plan == a.training_plan and sessions <= a.num_sessions:
            res = res + (a,)
            
    return res

#8
# Topic: dictionaries.
def athletes_by_trn_pln(aa: tuple) -> dict :
    tbl = {
        'beginner': 0,
        'intermediate': 0,
        'elite': 0
    }
    
    for a in aa:
        tbl[a.training_plan] = tbl[a.training_plan] + 1
        
    return tbl

#9
# topic : formatted strings, saving text files, lists?, 
#         typing conversions
def io_dump_into_txt( path :str, aa: tuple, no_sessions):
    fd = open(path,'w')
    res = ()
    
    for a in aa:
        if a.num_sessions > no_sessions:
            fd.write(f"Name: {a.name:<15} Weight: {a.weight:<5} Sessions:{a.num_sessions}\n")
            res = res + (a,)
    fd.close()
    return len(res),len(aa)
            

#10 
# IO : paint an stack
def io_draw_stack(N):
    rows = (N + 1) // 2
    
    for i in range(rows):
       for j in range((rows - 1) - i):
            print(' ', end='')
       for j in range(2 * i + 1):
            print('*', end='')
       print()
       
    return


    
