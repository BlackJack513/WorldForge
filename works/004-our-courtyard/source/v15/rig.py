# Incremental offsets in metres, neutral on both ends.
def out(d,a,b,c,e):
    return [(1,(0,0,0)),(a,(0,0,0)),(b,d),(c,d),(e,(0,0,0))]
positions={'ENTRY_0':out((1.61,0,0),8,60,137,189),
           'ENTRY_1':out((.81,0,0),8,60,137,189),
           'E15hatch':out((0,0,.51),65,90,121,147),
           'E15kit':out((.474,0,0),202,234,278,310),
           'E15drawer_2':out((.298,0,0),219,248,294,325)}

