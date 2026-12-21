def find_gradient_val(a: float, b: float, c: float,x0: float) -> float:
    return (2*a*x0 + b)
    
def gradient_descent_quadratic(a: float, b: float, c: float, x0: float, lr: float, steps: int) -> float:
    """
    Returns the final scalar x after the requested iterations.
    """
    for i in range(steps):
       gradient = find_gradient_val(a,b,c,x0)
       x0 = x0 - (lr*gradient) 
    return x0