import sys; args = sys.argv[1:]

board = args[0]

outputfile = open('tetrisout.txt', 'w')

rowboard = {}
for i in range(0, 20):
    rowboard[i] = list(board[i*10:i*10+10])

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

pointcount = 0

pieces = {1: ([0,0,0,0],[1,1,1,1]), 2: ([0],[4]), 3: ([0,0],[2,2]),
4: ([0,0,0],[1,2,1]), 5: ([0,1],[3,1]), 6: ([1,0,1],[1,2,1]), 7: ([1,0],[1,3]), 
8: ([0,0,1],[1,2,1]), 9: ([1,0],[2,2]), 10: ([1,0,0],[1,2,1]), 11: ([0,1],[2,2]),
12: ([0,0,0],[2,1,1]), 13: ([0,2],[3,1]), 14: ([1,1,0],[1,1,2]), 15: ([0,0],[1,3]),
16: ([0,0,0],[1,1,2]), 17: ([0,0],[3,1]), 18: ([0,1,1],[2,1,1]), 19: ([2,0],[1,3])}

finalboards = []

def printboard(board):
    for i in range(0, 200, 10):
        for j in range(0, 10):
            print(board[i+j], end="", file = outputfile)
        print("", file = outputfile)

for piece in pieces.values():
    bottoms, lengths = piece
    allpieces = []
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
        if st != "GAME OVER":
            for v in range(0, 20):
                eachrow = list(st[v*10:v*10+10])
                if " " not in eachrow:
                    st = "          " + st[0:v*10] + st[v*10+10:]
            # printboard(st)
        print(st, file = outputfile)
        finalboards.append(st)
# printboard(board)
outputfile.close()


# printboard(board)
# for b in range(0, len(endboardlist), 5):
#     printboard(endboardlist[b])
            
# if the board reaches the top, print GAME OVER

# output all of finalboards onto tetrisout.txt

# "                                                                                                                                                      ##   ##   #### #####  #########  ###### ##### ####"

# "                              ######### ######### ######### ######### ######### ######### ######### ######### ######### ######### ######### ######### ######### ######### ######### ######### ######### "






