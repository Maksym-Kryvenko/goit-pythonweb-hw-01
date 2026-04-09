from abc import ABC, abstractmethod
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("FabricPattern")

class Vehicle(ABC):

    @abstractmethod
    def start_engine(self) -> None:
        pass

class VehicleFactory(ABC):

    @abstractmethod
    def create_car(self, make: str, model: str) -> Vehicle:
        pass
    
    @abstractmethod
    def create_motorcycle(self, make: str, model: str) -> Vehicle:
        pass
    
class Car(Vehicle):
    def __init__(self, make: str, model: str, speed_units: str, speed_limit: int) -> None:
        self.make = make
        self.model = model
        self.speed_units = speed_units
        self.speed_limit = speed_limit

    def start_engine(self) -> None:
        logger.info(f"{self.make} {self.model}: Двигун запущено")
        logger.info(f"Зверніть увагу, що даному регіоні швидкість вимірюється в {self.speed_units} (обмеження {self.speed_limit} {self.speed_units})")

class Motorcycle(Vehicle):
    def __init__(self, make: str, model: str, speed_units: str, speed_limit: int) -> None:
        self.make = make
        self.model = model
        self.speed_units = speed_units
        self.speed_limit = speed_limit

    def start_engine(self) -> None:
        logger.info(f"{self.make} {self.model}: Мотор заведено")
        logger.info(f"Зверніть увагу, що даному регіоні швидкість вимірюється в {self.speed_units} (обмеження {self.speed_limit} {self.speed_units})")

class USVehicleFactory(VehicleFactory):
    
    def __init__(self) -> None:
        self.region = "US Spec"
        self.speed_units = "mph"
        self.speed_limit = 40

    def create_car(self, make: str, model: str) -> Car:
        return Car(make, f"{model} ({self.region})", self.speed_units, self.speed_limit)
    
    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        return Motorcycle(make, f"{model} ({self.region})", self.speed_units, self.speed_limit)

class EUVehicleFactory(VehicleFactory):
    
    def __init__(self) -> None:
        self.region = "EU Spec"
        self.speed_units = "km/h"
        self.speed_limit = 50

    def create_car(self, make: str, model: str) -> Car:
        return Car(make, f"{model} ({self.region})", self.speed_units, self.speed_limit)
    
    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        return Motorcycle(make, f"{model} ({self.region})", self.speed_units, self.speed_limit)


# Використання
us_factory = USVehicleFactory()
vehicle1 = us_factory.create_car("Toyota", "Corolla")
vehicle1.start_engine()

eu_factory = EUVehicleFactory()
vehicle2 = eu_factory.create_motorcycle("Harley-Davidson", "Sportster")
vehicle2.start_engine()