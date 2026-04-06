from abc import ABC, abstractmethod
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("FabricPattern")

class Vehicle(ABC):

    @abstractmethod
    def start_engine(self):
        pass

class VehicleFactory(ABC):

    @abstractmethod
    def create_car(self, make, model):
        pass
    
    @abstractmethod
    def create_motorcycle(self, make, model):
        pass
    
class Car(Vehicle):
    def __init__(self, make, model):
        self.make = make
        self.model = model

    def start_engine(self):
        logger.info(f"{self.make} {self.model}: Двигун запущено")

class Motorcycle(Vehicle):
    def __init__(self, make, model):
        self.make = make
        self.model = model

    def start_engine(self):
        logger.info(f"{self.make} {self.model}: Мотор заведено")

class USVehicleFactory(VehicleFactory):
    REGION = "US Spec"

    def create_car(self, make, model):
        return Car(make, f"{model} ({self.REGION})")
    
    def create_motorcycle(self, make, model):
        return Motorcycle(make, f"{model} ({self.REGION})")

class EUVehicleFactory(VehicleFactory):
    REGION = "EU Spec"

    def create_car(self, make, model):
        return Car(make, f"{model} ({self.REGION})")
    
    def create_motorcycle(self, make, model):
        return Motorcycle(make, f"{model} ({self.REGION})")


# Використання
us_factory = USVehicleFactory()
vehicle1 = us_factory.create_car("Toyota", "Corolla")
vehicle1.start_engine()

eu_factory = EUVehicleFactory()
vehicle2 = eu_factory.create_motorcycle("Harley-Davidson", "Sportster")
vehicle2.start_engine()