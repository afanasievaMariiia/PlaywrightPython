
from faker import Faker
import random
import string

class RandomData:
    def __init__(self):
        self.fake = Faker()

    def generate_random_first_name(self):
        return self.fake.first_name()
    def generate_random_last_name(self):
        return self.fake.last_name()
    def generate_random_email(self):
        return self.fake.email()
    def generate_random_phone_number(self):
        phone_number = self.fake.phone_number()

