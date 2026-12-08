class Car:
  #variable 
  brand = "Toyota"
  wheels = 4
  
  #function(Method)
  
  def accelerate(self):
    print("accelerate")
  def brake(self):
    print("Brake")
    
car1 = Car()

print(car1.brand)
print(car1.wheels)
car1.accelerate()
car1.brake()