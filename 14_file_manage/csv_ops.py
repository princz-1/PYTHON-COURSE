# Working With CSV Files
 
# Read Data  

with open('students.csv', 'r') as file_data:
    print(file_data.read())

print("=" * 50)

# Customers Requirment: Fetch me all students from Jaipur
with open('students.csv', 'r') as file_data:
    print(file_data.read().find("Jaipur"))

print("=" * 50)

# Using CSV Module
# Customers Requirment: Fetch me all students from Jaipur
import csv
with open('students.csv', 'r') as file_data:
    csv_reader = csv.reader(file_data)
    for row in csv_reader:
        # print(row)
        # print(row[-1])
        if row[-1] == "Jaipur":
            print(row)
        
print("=" * 50)


# Customers Requirment: Fetch me all students from Jaipur, Who are Doing internship with tcs 
import csv
with open('students.csv', 'r') as file_data:
    csv_reader = csv.reader(file_data)
    for row in csv_reader:
        # print(row)
        # print(row[-1])
        if row[1].endswith("@tcs.com") and row[-1] == "Jaipur":
            print(row)
        
print("=" * 50)


# Now Because of Business Requirment: Companies Data Set are Changed / Updated -----> sample 
import csv
with open('sample.csv', 'r') as file_data:
    csv_reader = csv.DictReader(file_data)
    for row in csv_reader:
        # print(row)
        # print(row[-1])
        # if row[2] == "Jaipur":
            print(row)
        
print("=" * 50)

#  Customers Requirment: Fetch me all students from Jaipur
import csv
with open('students.csv', 'r') as file_data:
    csv_reader = csv.DictReader(file_data)
    for row in csv_reader:
        # print(row)
        # print(row[-1])
        if row['address'] == "Jaipur":
            print(row)

print("=" * 50)



# Now Because of Business Requirment: Companies Data Set are Changed / Updated -----> sample 
#  Customers Requirment: Fetch me all students from Jaipur
import csv
with open('sample.csv', 'r') as file_data:
    csv_reader = csv.DictReader(file_data)
    for row in csv_reader:
        # print(row)
        # print(row[-1])
        if row['address'] == "Jaipur":
            print(row)

print("=" * 50)


#Write Data to CSV
with open('emp.csv', 'w') as file_data:
    csv = csv.writer(file_data)
    csv.writerow(['name', 'mobile', 'address', 'email'])
    csv.writerow(['prince', '8690914465', 'Partapur', 'prince@gmail.com'])

    