import json

# 1
data = {
    "Model": "Malibu",
    "Rang": "Qora",
    "Yil": 2020,
    "Narh": 40000
}

print(json.dumps(data))

# 2
talaba_json = """{"ism":"Zufarbek","familiya":"Matyaqubov","tyil":2011}"""

talaba = json.loads(talaba_json)

print(talaba["ism"], talaba["familiya"])

# 3
with open("data.json", "w") as file:
    json.dump(data, file)

with open("talaba.json", "w") as file:
    json.dump(talaba, file)

# 4
with open("data.json", "r", encoding="utf-8") as file:
    talabalar = json.load(file)

for talaba in talabalar["student"]:
    print(talaba["name"], talaba["lastname"], talaba["year"], "-kurs,", talaba["faculty"], "Fakultet talabasi")