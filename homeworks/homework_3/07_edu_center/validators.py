class BaseValidator:
    def __set_name__(self, owner, name):
        self.private_name = "_" + name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name)


class AgeValidator(BaseValidator):
    def __set__(self, instance, age):
        if type(age) is not int:
            raise TypeError("age must be an integer")
        if age < 0:
            raise ValueError("age must be >= 0")
        if age > 100:
            raise ValueError("age must be <= 100")
        setattr(instance, self.private_name, age)


class EmailValidator(BaseValidator):
    def __set__(self, instance, email):
        if not isinstance(email, str):
            raise TypeError("email must be a string")
        if "@" not in email:
            raise ValueError("email must contain @")
        setattr(instance, self.private_name, email.strip())


class AverageGradeValidator(BaseValidator):
    def __set__(self, instance, value):
        if type(value) not in (int, float):
            raise TypeError("average grade must be a number")
        if not 0 <= value <= 100:
            raise ValueError("average grade must be between 0 and 100")
        setattr(instance, self.private_name, value)

class HourlyRateValidator(BaseValidator):
    def __set__(self, instance, value):
        if type(value) not in (int, float):
            raise TypeError("rate value must be a number")
        if value <= 0:
            raise ValueError("rate value must be > 0")
        setattr(instance, self.private_name, value)