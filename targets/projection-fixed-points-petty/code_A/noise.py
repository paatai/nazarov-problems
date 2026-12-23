import sys; sys.argv=['x','1','0']; exec(open('monotone_test.py').read().split('worst=-9')[0])
for A in ([[4.45**2,4.45**2,4.81**2],[.9253**2,.9253**2,.4586**2],[13.58**2,13.58**2,10.37**2]],[[1,1,1.]],[[9,9,.1],[.1,.1,4]]):
    d=defect(np.array(A)); print('revolution, exact value 0: max',d.max(),'min',d.min())
