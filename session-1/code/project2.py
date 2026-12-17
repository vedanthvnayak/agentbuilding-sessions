from pydantic import BaseModel, ValidationError

# class Student(BaseModel):
#     roll_no: int
#     name: str
#     branch: str
#     dob: str


# try:
#     a = Student(roll_no="1",name="vedanth",branch="cse",dob="01/01/2000")
#     print(a)
# except ValidationError as s:
#     print(s)
#     print("hi all")



# try:
#     a = "a" + 3
#     print(a)
#     print("this is try section")
# except Exception as c:
#     print(c)
#     print("this is except section")
# finally:
#     print("this is always printing")
#     print("this is finally section")



# {
#   "name": "Lakshmi",
#   "area": "Vijayanagar",
#   "items_ordered": ["2 kg rice", "1 litre oil"],
#   "items_missing": ["1 litre oil"],
#   "wants": "Please send the missing oil today."
# }

class CustomerMessageDetails(BaseModel):
    name : str
    area : str
    items_ordered : list[list[int]]
    items_missing : list[str]
    wants : str

cust1 = CustomerMessageDetails(
    name = "vedanth",
    area = "Banglore",
    items_ordered = [[12],[34]],
    items_missing = ["1 litre oil"],
    wants = "Please send the missing oil today."
)

print(cust1)