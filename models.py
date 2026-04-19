from pydantic import BaseModel

class Products(BaseModel):
    id:int
    name:str
    description:str
    price:float

'''
    def __init__(self,id:int,name:str,description:str,price:float):
        self.id=id
        self.name=name
        self.description=description
        self.price=price
'''        
