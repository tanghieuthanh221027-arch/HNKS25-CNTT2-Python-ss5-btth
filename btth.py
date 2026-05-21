number_of_employees = int(input('Enter number of employees : '))

for employees in range(1, number_of_employees + 1):
    employee_name = input('Enter name : ')
    working_days = int(input('Enter number of working_days : '))

    if working_days < 0 or working_days > 22:
        print('Invalid data !')
        continue

    if working_days == 0:
        print('The staff are on leave for the entire month !')
    else:
        print(f'{employee_name} : ' , end = '')

        for i in range(1):
            for j in range(working_days):
                print('*', end='')
        print()

        if working_days >= 18:
            status = 'Work hard !'
        elif working_days < 10:
            status = 'Work less !'
        else:
            status = 'Work normal !'

        print(status)