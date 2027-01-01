# Lift spines and sky gardens frame the atrium.
group('09 | 换乘层 · 空中花园')
for s in range(4):
    c=[orange,mint,red,gold][s]
    for x in (-47,-24,0,24,47):
        for k in [-1,1]:
            box(x+k*1.84,59.36,65,.43,1.24,130,steel)
            box(x+k*1.84,58.69,65,.14,.17,130,c)
        box(x,59.59,65,3.41,.84,130,ink)
        for j in range(10):
            box(x,59.06,j*13+6.5,2.97,.33,12.48,'3f6e81')
            box(x-.79,58.85,j*13+6.5,.34,.14,12.48,air)
            box(x+.89,58.85,j*13+6.5,.085,.14,12.48,ice)
            if x==0 and j%2==0:
                sign(0,58.17,j*13+5.46,('NWSE'[s]+'  %02d'%(j*5+1)),9.4,4.33,ink,sun)
        for j in range(2):
            z=R.randint(1,18)*2.6+65*j+2
            box(x,58.21,z,3.49,1.44,4.13,c)
            box(x,57.46,z,3,.2,2.43,ink)
            box(x,57.33,z,2.76,.11,2.06,air)
            box(x,57.24,z,.12,.09,2.06,navy)
    for j in range(1,10):
        z=j*13
        box(0,59.81,z-.32,120,.38,.63,ink)
        box(0,59.59,z-.14,120,.14,.12,c)
    for j in range(3):
        z=26+39*j
        box(0,57.41,z-.51,120,5.12,1,navy)
        box(0,57.37,z-.09,120,5.18,.18,light)
        box(0,54.81,z-.43,120,.14,.33,c)
        if j==1:
            for b in [-1,1]:rail(40*b,54.91,z,39.93)
        else:rail(0,54.91,z,119.93)
        for x in range(-54,55,12):
            tree(x,56.48,3.6,z)
        for k in range(13):human(-52+8.32*k,55.54,z,k%4,k)
    for b in (-1,1):
        box(58*b,58,65,4,4,130,steel)
        box(58*b,55.96,65,2.6,.15,130,c)
        for j in range(10):
            box(58*b,55.82,13*j+4,2.61,.17,4,navy)
    # roof perimeter
    box(0,60,131,120,.43,2,navy)
    box(0,60,132,120,.54,.32,c)
    for x in (-45,-15,15,45):
        box(x,75.76,130.63,7,32,.52,fog)
        box(x,75.76,130.93,6.5,31.8,.12,ink)
        for j in range(7):
            box(x,63+j*4.2,131,6.2,.15,.14,orange)
    finish('升降机 · '+'北西南东'[s],a=s*D)
exec((ROOT/'source/decks.py').read_text('utf8'))

