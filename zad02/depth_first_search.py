odwiedzony = []

drzewo={
    1:[2,3],
    2:[1,4],
    3:[1,5]
    4:[2],
    5:[3]
}

def DFS(x):
    odwiedzony.append(x)
    for sasiad in drzewo[x]
        if sasiad not in odwiedzony:
            DFS(sasiad)

DFS(1)
