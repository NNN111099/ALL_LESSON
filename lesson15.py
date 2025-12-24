# lox = "Emirlaan fiona 🧔‍♀️🧔‍♀️🧔‍♀️ "
# print(lox)


from abc import ABC, abstractmethod
class Car(ABC):
    def __init__(self, CarNumber:str , CheckInTime: float = 0.0 ,):
        self.CarNumber = CarNumber
        self.CheckInTime = float(CheckInTime)


    @abstractmethod
    def sound(self):
        pass



class ParkingSpot(Car):
    def __init__(self, Place:str , CarNumber:str , CheckInTime: float = 0.0 ,):
        self.Place = Place
        self.CarNumber = CarNumber
        self.CheckInTime = float(CheckInTime)


a = str(input("Your car number:"))
b = float(input("Your check in time:"))
c = str(input("Place:"))
print(input("Your car is parked."))




class PaarkingLot(Car):
    def __init__(self, TotalSpots:int , AvailableSpots:int , CarNumber:str , CheckInTime: float = 0.0 ,):
        self.TotalSpots = int(TotalSpots)
        self.AvailableSpots = int(AvailableSpots)
        self.CarNumber = CarNumber
        self.CheckInTime = float(CheckInTime)
        self.parked_cars = {}
    
    def park_car(self , CarNumber:str ,CheckInTime: float = 0.0):
        if self.AvailableSpots > 0:
            self.AvailableSpots -= 1
            self.parked_cars[CarNumber] = CheckInTime
            print(f"Car {CarNumber} parked successfully.")
        else:
            print("No available spots.")
    def remove_car(self, CarNumber:str):
        if CarNumber in self.parked_cars:
            self.AvailableSpots += 1
            del self.parked_cars[CarNumber]
            print(f"Car {CarNumber} removed successfully.")
        else:
            print(f"Car {CarNumber} not found.")




class Balance(Car):
    def __init__(self, CarNumber:str ,  CheckInTime: float = 0.0 , Balance: float = 0.0, ParkingLot = None):
        self.CarNumber = CarNumber
        self.CheckInTime = float(CheckInTime)
        self.Balance = float(Balance)
        self.ParkingLot = ParkingLot if ParkingLot is not None else ParkingLot(10, 10)

    def add_funds(self, amount: float):
        self.Balance += amount
        print(f"Added funds: {amount}. New balance: {self.Balance}")

    def deduct_funds(self, amount: float):
        if self.Balance >= amount:
            self.Balance -= amount
            self.amount = float(amount)
            print(f"Deducted funds: {self.amount}. New balance: {self.Balance}")
        else:
            print("Insufficient funds.")
            self.Balance += amount
            print("Transaction cancelled.")
            return self.deduct_funds
        






    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    # def add_funds(self, amount: float):
    #     self.Balance +=amount
    #     print("Added funds successfully.")
    #     return self.add_funds
    
    # def deduct_funds(self, amount:float):
    #     self.Balance -= amount
    #     print("Deducted funds successfully.")
    #     return self.deduct_funds
    
    #     if self.Balance < 0:
    #         print("Insufficient funds.")
    #         self.Balance += amount
    #         print("Transaction cancelled.")
    #         return self.deduct_funds
        
    

