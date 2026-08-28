class wacky:
    def __init__(self, value):
        if value <= 0:
            raise ValueError("Elements of W must be positive real numbers.")
        self.value = value

    # Addition in W: x + y = xy
    def __add__(self, other):
        return W(self.value * other.value)

    # Scalar multiplication in W: c*x = x^c
    def __rmul__(self, scalar):
        return W(self.value ** scalar)

    # Allows two W elements to be compared
    def __eq__(self, other):
        if isinstance(other, wacky):
            return self.value == other.value
        return False

    # Controls how the object is displayed
    def __repr__(self):
        return f"W({self.value})"


# this code should run
if __name__=="__main__":
    x = wacky(2)
    y = wacky (1/2)
    z = wacky(4)
    q = wacky(5)
    s=-y+3*x-z

    print(s) # check that this is the expected value
    print(q == x ) # this should be False.
