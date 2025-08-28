import sys; args = sys.argv[1:]
import random
import time
import pickle

def printboard(board):
    for count in range(20):
        print(' '.join(list(("|" + board[count * 10: (count + 1) * 10] + "|"))), " ", count)
    print("=======================")
    print()
    print("  0 1 2 3 4 5 6 7 8 9  ")
    print()

# PARAMETERS -------------

# Number of trials that the fitness function averages the point totals of
NUM_TRIALS = 5
# Total population of strategies
POPULATION_SIZE = 500
# Number of clones for the next generation
NUM_CLONES = 25
# Chance of a mutation to the strategy
MUTATION_CHANCE = .1
# Size of tournament groups
TOURNAMENT_SIZE = 100
# Chance of moving to the next node in a tournament
TOURNAMENT_WIN_PROBABILITY = .9


# Fitness Function -------------
ccount = 1
highest = 0
def fitness_function(strategy):
    global ccount
    global i
    global highest
    game_scores = []
    for count in range(0, NUM_TRIALS):
        game_scores.append(play_game(strategy))
    print("From Generation " + str(i) + ", Strategy #" + str(ccount) + " ", end = "")
    print(game_scores, end = "")
    print(", the average was ", end = "")
    myavgsum = sum(game_scores)/len(game_scores)
    print(myavgsum)
    ccount+=1
    if myavgsum > highest:
        highest = myavgsum
    return myavgsum

# Play Game
pieces = {0: [([0,0,0,0],[1,1,1,1]),([0],[4])], 1: [([0,0],[2,2])],
2: [([0,0,0],[1,2,1]),([0,1],[3,1]),([1,0,1],[1,2,1]),([1,0],[1,3])], 
3: [([0,0,1],[1,2,1]),([1,0],[2,2])], 4: [([1,0,0],[1,2,1]),([0,1],[2,2])],
5: [([0,0,0],[2,1,1]),([0,2],[3,1]),([1,1,0],[1,1,2]),([0,0],[1,3])],
6: [([0,0,0],[1,1,2]),([0,0],[3,1]),([0,1,1],[2,1,1]),([2,0],[1,3])]}

def play_and_print_game(strategy):

    board = "                                                                                                                                                                                                        "
    points = 0
    while board != "GAME OVER" and board != "":
        piece = pieces[random.randint(0, 6)]
        colboard = {}
        for i in range(0, 10):
            zzz = []
            for j in range(0, 200, 10):
                zzz.append(board[j+i])
            colboard[i] = zzz
        tops = []
        for key in colboard:
            if "#" in colboard[key]:
                tops.append(colboard[key].index("#"))
            else: 
                tops.append(20)

        currenthighest = -1
        currentboard = ""
        currentlineclears = -1
        for orientation in piece:
            bottoms, lengths = orientation
            for i in range(0, 10-(len(bottoms)-1)):
                finalindexs = []
                mycolu = -1
                mypieceind = -1
                myvalue = 10000
                myvallist = []
                for j in range(0, len(bottoms)):
                    myvallist.append(tops[i+j]+bottoms[j])
                    if tops[i+j]+bottoms[j] < myvalue:
                        myvalue = tops[i+j]+bottoms[j]
                        mycolu = i+j
                        mypieceind = j
                #print(mycolu, mypieceind, myvalue, myvallist, tops)
                mainind = (tops[mycolu]-1)*10+mycolu
                for j in range(0, len(bottoms)):
                    topofcol = (mainind-mypieceind+j)+(10*(bottoms[mypieceind]-bottoms[j]))-(10*(lengths[j]-1))
                    if topofcol > -1:
                        for k in range(0, lengths[j]):
                            finalindexs.append((mainind-mypieceind+j)+(10*(bottoms[mypieceind]-bottoms[j]))-(10*k))
                    else:
                        finalindexs.append(-1)
                st = board
                for index in finalindexs:
                    if index == -1:
                        st = "GAME OVER"
                        break
                    else:
                        st = st[0:index] + "#" + st[index+1:]
                countlineclears = 0
                if st != "GAME OVER":
                    for v in range(0, 20):
                        eachrow = list(st[v*10:v*10+10])
                        if " " not in eachrow:
                            st = "          " + st[0:v*10] + st[v*10+10:]
                            countlineclears+=1
                    # printboard(st)
                poss_board = st
                poss_score = heuristic(poss_board, strategy, countlineclears)
                if poss_score > currenthighest:
                    currenthighest = poss_score
                    currentboard = poss_board
                    currentlineclears = countlineclears
                # Keep track of the board with the highest heuristic score however you like!
        board = currentboard
        printboard(board)
        if currentlineclears == 1:
            points+=40
        elif currentlineclears == 2:
            points+=100
        elif currentlineclears == 3:
            points+=300
        elif currentlineclears == 4:
            points+=1200
    return points

def play_game(strategy):
    board = "                                                                                                                                                                                                        "
    points = 0
    while board != "GAME OVER" and board != "":
        piece = pieces[random.randint(0, 6)]
        colboard = {}
        for i in range(0, 10):
            zzz = []
            for j in range(0, 200, 10):
                zzz.append(board[j+i])
            colboard[i] = zzz
        tops = []
        for key in colboard:
            if "#" in colboard[key]:
                tops.append(colboard[key].index("#"))
            else: 
                tops.append(20)

        currenthighest = -1
        currentboard = ""
        currentlineclears = -1
        for orientation in piece:
            bottoms, lengths = orientation
            for i in range(0, 10-(len(bottoms)-1)):
                finalindexs = []
                mycolu = -1
                mypieceind = -1
                myvalue = 10000
                myvallist = []
                for j in range(0, len(bottoms)):
                    myvallist.append(tops[i+j]+bottoms[j])
                    if tops[i+j]+bottoms[j] < myvalue:
                        myvalue = tops[i+j]+bottoms[j]
                        mycolu = i+j
                        mypieceind = j
                #print(mycolu, mypieceind, myvalue, myvallist, tops)
                mainind = (tops[mycolu]-1)*10+mycolu
                for j in range(0, len(bottoms)):
                    topofcol = (mainind-mypieceind+j)+(10*(bottoms[mypieceind]-bottoms[j]))-(10*(lengths[j]-1))
                    if topofcol > -1:
                        for k in range(0, lengths[j]):
                            finalindexs.append((mainind-mypieceind+j)+(10*(bottoms[mypieceind]-bottoms[j]))-(10*k))
                    else:
                        finalindexs.append(-1)
                st = board
                for index in finalindexs:
                    if index == -1:
                        st = "GAME OVER"
                        break
                    else:
                        st = st[0:index] + "#" + st[index+1:]
                countlineclears = 0
                if st != "GAME OVER":
                    for v in range(0, 20):
                        eachrow = list(st[v*10:v*10+10])
                        if " " not in eachrow:
                            st = "          " + st[0:v*10] + st[v*10+10:]
                            countlineclears+=1
                    # printboard(st)
                poss_board = st
                poss_score = heuristic(poss_board, strategy, countlineclears)
                if poss_score > currenthighest:
                    currenthighest = poss_score
                    currentboard = poss_board
                    currentlineclears = countlineclears
                # Keep track of the board with the highest heuristic score however you like!
        board = currentboard
        if currentlineclears == 1:
            points+=40
        elif currentlineclears == 2:
            points+=100
        elif currentlineclears == 3:
            points+=300
        elif currentlineclears == 4:
            points+=1200
    return points
# Heuristic
# Values for heuristic?
def heuristic(board, strategy, lineclears):
    b, d, f, h, i = strategy # As many variables as you want!
    value = 0
    if board == "GAME OVER":
        value = -10000000
    else:
    #Height of the tallest column
        colboard = {}
        for z in range(0, 10):
            zzz = []
            for j in range(0, 200, 10):
                zzz.append(board[j+z])
            colboard[z] = zzz
        tops = []
        for key in colboard:
            if "#" in colboard[key]:
                tops.append(20-colboard[key].index("#"))
            else: 
                tops.append(0)
        ttops = sorted(tops, reverse=True)
        # value += a * (ttops[0]-ttops[len(ttops)-1])
    #Amount of closed holes
    #For every top, if under that top there is a space, it is a hole
        holecount = 0
        for j in range(0, len(colboard)):
            for p in range(len(colboard[j])-tops[j], len(colboard[j])):
                if colboard[j][p] == " ":
                    holecount+=1
        value += b * holecount
    #Lowest unfilled block that isn't a hole (deepest well)
        #value += c * ttops[len(ttops)-1]
    #Sum of column heights
        mysum = 0
        for p in ttops:
            mysum+=p
        value += d * mysum
    #Bumpiness, or sum of the differences between adjacent column heights
        bump = 0
        for j in range(0, len(tops)-1):
            bump+=abs(tops[j]-tops[j+1])
        value += f * bump
    #Number of blocks on the board
        # blocount = 0
        # for blo in board:
        #     if blo == "#":
        #         blocount+=1
        # value += g * blocount
    #Max lines that can be cleared with a single "I"
        maxlines = 0
        rowspaces = {}
        for o in range(0, 20):
            ald = []
            for v in range(0, 10):
                if board[o+v] == " ":
                    ald.append(v)
            rowspaces[o] = ald
        for t in range(0, 19):
            if len(rowspaces[t]) == 1:
                addi = 1
                lines = 0
                while t+addi < 20 and len(rowspaces[t+addi]) == 1:
                    if rowspaces[t][0] == rowspaces[t+addi][0]:
                        lines += 1
                    addi+=1
                if lines > maxlines:
                    maxlines = lines
        value += h * 10 * maxlines
    #Lines that were just cleared
        # if lineclears != 0:
        #     print("lineclears " + str(lineclears))
        value += i * 10 * lineclears
    return value

def breedandmutate(parents):
    x = list(parents[0])
    y = list(parents[1])
    randy = random.randint(1, len(x)-1)
    myrandints = []
    child = []
    while len(myrandints) < randy:
        radnadn = random.randint(0, len(x)-1)
        while radnadn in myrandints:
            radnadn = random.randint(0, len(x)-1)
        myrandints.append(radnadn)
    for j in range(0, len(x)):
        if j in myrandints:
            child.append(x[j])
        else:
            child.append(y[j])
    if random.random() < MUTATION_CHANCE:
        child[random.randint(0, 4)] = random.uniform(-10, 10)
    child = tuple(child)
    return child

def selection(rankedgennie):
    ranked = []
    for i in rankedgennie.keys():
        ranked.append(i)
    newgen = []
    for i in range(0, NUM_CLONES):
        newgen.append(ranked[i])
    while len(newgen) < POPULATION_SIZE:
        group1 = []
        while len(group1) < TOURNAMENT_SIZE:
            randint = random.randint(0, POPULATION_SIZE-1)
            if randint not in group1:
                group1.append(randint)
        group1 = sorted(group1)
        group2 = []
        while len(group2) < TOURNAMENT_SIZE:
            randint = random.randint(0, POPULATION_SIZE-1)
            if randint not in group2:
                group2.append(randint)
        group2 = sorted(group2)
        winners = []
        winnum = -1
        while len(winners) < 1:
            winnum += 1
            if winnum == TOURNAMENT_SIZE-1:
                winners.append(ranked[group1[winnum]])
                break
            if random.random() > 1-TOURNAMENT_WIN_PROBABILITY:
                winners.append(ranked[group1[winnum]])
        winnum = -1
        while len(winners) < 2:
            winnum += 1
            if winnum == TOURNAMENT_SIZE-1:
                winners.append(ranked[group2[winnum]])
                break
            if random.random() > 1-TOURNAMENT_WIN_PROBABILITY:
                winners.append(ranked[group2[winnum]])
        bred = breedandmutate(winners)
        if bred not in newgen:
            newgen.append(breedandmutate(winners))
    rankedgen = {}
    mysum = 0
    for strat in newgen:
        rankedgen[strat] = fitness_function(strat)
        mysum+=rankedgen[strat]
    rankedgen = dict(sorted(rankedgen.items(), key=lambda item: item[1], reverse=True))
    print("My average is: " + str(mysum/POPULATION_SIZE))
    return rankedgen

mypop = []
i = 0
# Either load or create a new strategy depending on input, give the option
if input("Load a SAVED game (type S) or create a NEW game (type N)?  \n") == "N":
    # Population --------------
    for i in range(0, POPULATION_SIZE):
        liststrat = []
        for i in range(0, 5):        
            liststrat.append(random.uniform(-10, 10))
        mypop.append(tuple(liststrat))
    i = 0
    rankedgen2 = {}
    ranked = []
    mysum = 0
    for strat in mypop:
        rankedgen2[strat] = fitness_function(strat)
        mysum+=rankedgen2[strat]
    rankedgen2 = dict(sorted(rankedgen2.items(), key=lambda item: item[1], reverse=True))
    mypop = rankedgen2
else:
    print("Population Loaded!")
    with open('savepop.pickle', 'rb') as f:
        mypop = pickle.load(f)
    with open('savegennum.pickle', 'rb') as f:
        i = pickle.load(f)

somerandomnum = 0
while somerandomnum == 0:
    myin = input("Watch the BEST game (type W), SAVE (type S), or CONTINUE to a new generation (type C)? \n")
    if myin == "W":
        for strategy in mypop.keys():
            play_and_print_game(strategy)
            break
    elif myin == "S":
        with open('savegennum.pickle', 'wb') as f:
            pickle.dump(i, f)
        with open('savepop.pickle', 'wb') as f:
            pickle.dump(mypop, f)
        print("Population Saved!")
        somerandomnum = 10
    else:
        i+=1
        ccount = 0
        mysave = []
        print("Gen: " + str(i))
        mysave = selection(mypop)
        mypop = mysave
        print("In Generation " + str(i) + ", the best strategy had the value of " + str(highest))
        ccount = 0
        highest = 0

# Selection ---------------
# Clones or tournaments?

# Breeding ----------------
# 

# Mutation ----------------
# Add to or choose a new value for an existing value

