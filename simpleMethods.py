from typing import Callable
from time import time

def prettyPrint(tolerance: float, solution: float, iteration: float, deltaTime: float):
    """
    Prints results from functions with colour, and some nicer spacing.
    Its arguments are all provided from the other methods once they've converged.
    """
    toleranceLine = f"For Tolerance: \x1b[38;2;112;255;112m{tolerance:.8e}\x1b[0m"
    solutionLine = f"Solution: \x1b[38;2;112;255;112m{solution:.16f}\x1b[0m"
    iterationLine = f"At Iteration: \x1b[38;2;112;255;112m{int(iteration):d}\x1b[0m"
    timeLine = f"Ran for: \x1b[38;2;112;255;112m{deltaTime:.10f} s\x1b[0m"
    orderingList = [toleranceLine, solutionLine, iterationLine, timeLine]
    printBoxWall = 0 #starts at zero since it needs to determine the largest string via for loop.
    colourStrLengthCorrection = 23 # the escape characters are counted by len() but are invisible in print()
    for orderingVar in range(len(orderingList)):
        if len(orderingList[orderingVar]) > printBoxWall:
            printBoxWall = len(orderingList[orderingVar])
    return print("","-"*(printBoxWall-colourStrLengthCorrection),toleranceLine,iterationLine,timeLine,solutionLine,"-"*(printBoxWall-colourStrLengthCorrection),sep="\n",end="\n")

def bisect(func: Callable[[float], float], a: float, b: float, tolerance: float) -> float:
    '''
    Applies the bisection method to a provided function until an answer within or equal to
    the provided tolerance is determined. Total iterations loops are counted as well.
    
    func is expected to be a single variable function to perform the method on
    a is the lower argument
    b is the upper argument
        i.e. a<b, and both are inputted into func
        note that it is not actually necessary for a to be
        less than b. The program runs perfectly fine if a
        is the upper argument and b is the lower argument.
        all that is required is that func(a)*func(b) <= 0.
    tolerance is how close the answer needs to be to zero.
        e.g. tolerance=1e-10
        
    example of use:
    
    >>> bisect( lambda x: 1 + ( 1/(1 + x**4) - x )**3, -1, 2, 1e-10)
    -----------------------------
    For Tolerance: 1.00000000e-10
    At Iteration: 36
    Ran for: 0.0000000000 s
    Solution: 1.2747076427476713
    Out[263]: 1.2747076427476713
    '''
    fa, fb = func(a), func(b)
    if fa*fb>0:
        raise ValueError("Range Does Not Specifically Guarantee Existence of Root")
    if abs(fa)<=tolerance:
        prettyPrint(tolerance, a, 0, 0)
        return a
    if abs(fb)<=tolerance:
        prettyPrint(tolerance, b, 0, 0)
        return b

    i = 0
    startTime = time()    
    while True:
        i= i + 1
        xr = (a+b)/2
        fxr = func(xr)

        if abs(fxr)<=tolerance:
            prettyPrint(tolerance, xr, i, time()-startTime)
            return xr
        elif fa*fxr<0:
            b = xr
        elif fa*fxr>0:
            a = xr
   
            
def modifiedFalsePosition(func: Callable[[float], float], a: float, b: float, tolerance: float) -> float:
    '''
    Applies the modified false position method to a provided function until an answer
    within or equal to the provided tolerance is determined. Total iterations loops 
    are counted as well.
    
    func is expected to be a single variable function to perform the method on
    a is the lower argument
    b is the upper argument
        i.e. a<b, and both are inputted into func
    tolerance is how close the answer needs to be to zero.
        e.g. tolerance=1e-10
        
    example of use:
    
    >>> modifiedFalsePosition( lambda x: 1 + ( 1/(1 + x**4) - x )**3, -1, 2, 1e-10)
    -----------------------------
    For Tolerance: 1.00000000e-10
    At Iteration: 34
    Ran for: 0.0000264645 s
    Solution: 1.2747076427700716
    -----------------------------
    1.2747076427700716
    '''
    
    fa, fb = func(a), func(b)
    
    if fa*fb>0:
        raise ValueError("Range Does Not Specifically Guarantee Existence of Root")
    if abs(fa)<=tolerance:
        prettyPrint(tolerance, a, 0, 0)
        return a
    if abs(fb)<=tolerance:
        prettyPrint(tolerance, b, 0, 0)
        return b
    
    i = 0
    startTime = time()   
    
    while True:
        i= i + 1
        xr = (a*fb - b*fa)/(fb - fa)
        fxr = func(xr)

        if abs(fxr)<=tolerance:
            prettyPrint(tolerance, xr, i, time()-startTime)
            return xr
        elif fa*fxr<0:
            b = xr
            fb = fxr
            fa = fa/2
        elif fa*fxr>0:
            a = xr
            fa = fxr
            fb = fb/2
