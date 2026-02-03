import ExpenseTracker
analyzer=ExpenseTracker.ExpenseTracker()
while True:
    print('please select your option')
    print('1. Expense Logging')
    print('2.Dataloding and cleaning')
    print('3.Analysis and Metrics')
    print('4.Data Filtering')
    print('5.Visualization')

    option=int(input('Enter your option:'))
    match option:
        case 1:
            analyzer.add_expense()
            pass
        case 2:
            while True:
                print('please select your option')
                print('1.Dataloding ')
                print('2.Data cleaning')
                print('3.go back')
                option=int(input('Enter your option:'))
                match option:
                    case 1:
                        try:
                            print('==Load Dataset==')
                            file=input('Enter the path of dataset (CSV file):') 
                            analyzer.load_data(file)
                        except Exception as e:
                                print(e)
                        pass
                    case 2:
                        analyzer.clean_data()
                        pass
                    case 3:
                        break
                    case _:
                        print("Invalid choice ")
        case 3:
            analyzer.get_summary()
            pass
        case 4:
            condition=input('Enter condition:')
            analyzer.filter_expenses(condition)
            pass
        case 5:
            analyzer.visualize_data()
            pass
        case _:
            print("Invalid choice ")