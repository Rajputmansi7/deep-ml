import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
    """
    # Your code here
    if not h_coeffs:
        raise ValueError("h(x) value cannot be zero")

    def derv_val(coeffs,val):
        y=0.0
        dy=0.0
        degree=len(coeffs)-1
        for i, c in enumerate(coeffs):
            power=degree-i
            y+=c*(val**power)
            if power>0:
                dy+=power*c*(val**(power-1))
        return y,dy

    gx,der_g=derv_val(g_coeffs,x)
    hx,der_h=derv_val(h_coeffs,x)

    result=((der_g*hx)-(gx*der_h))/(hx**2)

    return result





