from pyamaze import maze, agent, textLabel
from queue import PriorityQueue

def h(cell1, cell2):
    x1, y1 = cell1
    x2, y2 = cell2

    return abs(x1 - x2) + abs(y1 - y2)

def aStar(m):
    start=(m.rows, m.cols)
    g_score = {cell: float('inf') for cell in m.grid}
    g_score[start] = 0
    f_score = {cell: float('inf') for cell in m.grid}
    f_score[start] = h(start, (1, 1))

    aPath = {}

    open= PriorityQueue()
    open.put((h(start, (1, 1)), h(start, (1, 1)), start))

    while not open.empty():
        currcell = open.get()[2]
        if currcell == (1, 1):
            break
        for d in 'ESNW':
            if m.maze_map[currcell][d] == True:
                if d == 'E':
                    childcell = (currcell[0], currcell[1] + 1)
                elif d == 'W':
                    childcell = (currcell[0], currcell[1] - 1)
                elif d == 'S':
                    childcell = (currcell[0] + 1, currcell[1])
                else:
                    childcell = (currcell[0] - 1, currcell[1])

                temp_g_score = g_score[currcell] + 1
                temp_f_score = temp_g_score + h(childcell, (1, 1))

                if temp_f_score < f_score[childcell]:
                    g_score[childcell] = temp_g_score
                    f_score[childcell] = temp_f_score
                    open.put((temp_f_score, h(childcell, (1, 1)), childcell))
                    aPath[childcell] = currcell
    
    if (1,1) not in aPath:
        print("Goal not reachable")
        return {}

    fwdPath={}
    cell=(1, 1)
    while cell != start:
        fwdPath[aPath[cell]]=cell
        cell=aPath[cell]

    return fwdPath

if __name__ == '__main__':
    m=maze(10,10)
    m.CreateMaze()
    Path=aStar(m)

    a=agent(m,footprints=True)
    m.tracePath({a:Path})
    l=textLabel(m,'A* Path Length', len(Path)+1)

    m.run() 