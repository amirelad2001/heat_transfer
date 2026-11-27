





class Body:
    def __init__(self,mass,C,T):
        if mass <= 0:
            raise ValueError("mass must be bigger then 0")
        if C <=0:
            raise ValueError("specific heat (C) must be bigger then 0")
        if T<0:
            raise ValueError("temperature must be bigger then 0 and in celsius")

        self.mass=mass
        self.C=C
        self.T=T

    def heat_adding(self,heat):
        delta_T=heat/(self.mass*self.C)
        new_T=self.T+delta_T
        if new_T<0:
            raise ValueError("temperature must be bigger then 0 and in celsius")
        self.T=new_T
        return self.T

if __name__ == "__main__":
    body = Body(100,0.15,200)
    
    temp_A = body.heat_adding(20)
    print(temp_A)
    temp_B = body.heat_adding(-40)
    print(temp_B)
    