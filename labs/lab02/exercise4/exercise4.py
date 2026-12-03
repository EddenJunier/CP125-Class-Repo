def check_collision(x1, y1, w1, h1, x2, y2, w2, h2):
    """
    Checks if two rectangles are colliding (overlapping).
    Parameters:
    x1, y1: Top-left coordinate of Rectangle 1
    w1, h1: Width and Height of Rectangle 1
    x2, y2: Top-left coordinate of Rectangle 2
    w2, h2: Width and Height of Rectangle 2  
    Returns:
    True if rectangles overlap, False otherwise
    """
    left_of = (x1 + w1) <= x2
    
    right_of = x1 >= (x2 + w2)
    
    above = (y1 + h1) <= y2
    
    below = y1 >= (y2 + h2)
    
    return not (left_of or right_of or above or below)