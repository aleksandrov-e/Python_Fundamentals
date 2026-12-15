company = {}
command = input()
while command != "End":
    command = command.split(" -> ")
    company_name = command[0]
    employee_id = command[1]
    if company_name not in company:
        company[company_name] = []
    if employee_id not in company[company_name]:
       company[company_name].append(employee_id)
    command = input()

for key, value in company.items():
    print(f"{key}")
    for employee in value:
        print(f"-- {employee}")
