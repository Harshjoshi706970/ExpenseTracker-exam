import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns




class ExpenseTracker:
    def __init__(self):
    
        self.data = pd.DataFrame(columns=["Date", "Amount", "Category", "Description"])


    def add_expense(self,date=None, amount=None, category=None, description=None):
        
        if date is None:
            date = input("Enter date (YYYY-MM-DD): ")
        if amount is None:
            amount = float(input("Enter amount: "))
        if category is None:
            category = input("Enter category: ")
        if description is None:
            description = input("Enter description: ")

        add_exp = {
            "Date": date,
            "Amount": amount,
            "Category": category,
            "Description": description
        }
        self.data.loc[len(self.data)] = [date, amount, category, description]
        print("Expense added .")

    def load_data(self,file_path):
        import pandas as pd
        try: 
            self.data=pd.read_csv(file_path)
            print('Dattaset loded')
        except Exception as e:
            print(e)

    def clean_data(self):
        print('==========Handle Missing Data==========')
        while True:
            print('Please select an option:')
            print('1.Display rows with missing values')
            print('2.Fill missing values with mean')
            print('3.Drop rows with missing values')
            print('4.Replace missing values with a specific value')
            print('5.Go back')
            
            option=int(input('Enter your choice:'))
            try:
                match option:
                    case 1:#Display rows with missing values
                        try:
                            df=self.data
                            if df.isnull().values.any():
                                print('Missing values found')
                                print(df.isnull().sum())
                            else:
                                print('there is no missing data')
                        except Exception as e:
                            print(e)        
                    case 2:#Fill missing values with mean
                        try:
                            df=self.data
                            df.fillna(df.mean(numeric_only=True),inplace=True)
                            print('verify')
                            print(df.isnull().sum())
                        except Exception as e:
                            print(e)
                    case 3:#Drop rows with missing values
                        try:    
                            df=self.data
                            df.dropna(inplace=True)
                            print('verify')
                            print(df.isnull().sum())
                        except Exception as e:
                            print(e)    
                    case 4:#Replace missing values with a specific value
                        try:
                            A=input('Enter specificvalue to replace missing value  ')
                            df=self.data
                            df.fillna(A,inplace=True)
                            print('verify')
                            print(df.isnull().sum())
                        except Exception as e:
                            print(e)
                        pass
                    case 5:
                        break
                    case _:
                        print("Invalid choice ❌")
            except Exception as e:
                print(e)




    def get_summary(self):
        total = self.data["Amount"].sum()
        average = self.data["Amount"].mean()

        print('Total Expense:', total)
        print('Average Expense:', average)

        pass

    def filter_expenses(self,condition):
        filtered_data = self.data

        if "Category" in condition:
            filtered_data = filtered_data[
                filtered_data["Category"] == condition["Category"]
            ]

        if "Amount" in condition:
            min_amt, max_amt = condition["Amount"]
            filtered_data = filtered_data[
                (filtered_data["Amount"] >= min_amt) &
                (filtered_data["Amount"] <= max_amt)
            ]

        if "Date" in condition:
            start, end = condition["Date"]
            filtered_data = filtered_data[
                (filtered_data["Date"] >= start) &
                (filtered_data["Date"] <= end)
            ]

        print(filtered_data)

        pass
    def generate_report(self):
        pass

    def visualize_data(self):
        import matplotlib.pyplot as plt
        import seaborn as sns
        print('==========Data Visualization==========')
        try:
            while True:
                print('Please select an option:')
                print('1.Bar Plot')
                print('2.line Plot')
                print('3.Pie Chart')
                print('4.Histogram')
                print('7.Go back')
                
                option=int(input('Enter your choice:'))
                match option:
                    case 1:#Bar Plot
                        data=self.data
                        print(data.columns)
                        x=input('Enater x-axis column name:')
                        y=input('Enter y-axis column name:')
                        print('Generating bar plot...')
                        self.view=sns.barplot(x=x,y=y,data=data)
                        print('Barplot displayed successfully')
                        plt.show()
                        pass
                    case 2:#line Plot   
                        data=self.data
                        print(data.columns)
                        x=input('Enater x-axis column name:')
                        y=input('Enter y-axis column name:')
                        print('Generating line plot...')
                        self.view=sns.lineplot(x=x,y=y,data=data)
                        print('line Plot displayed successfully')
                        plt.show()
                        
                        pass
                    case 3:#Pie Chart
                        data=self.data
                        print(data.columns)
                        x=input('Enater labels column name:')
                        y=input('Enter value column name:')
                        print('Generating Pie Chart...')
                        self.view=plt.pie( data[y],labels=data[x],autopct='%1.1f%%',startangle=90)
                        print('Pie Chart displayed successfully')
                        plt.show()
                        pass
                    case 4:#Histogram
                        data=self.data
                        print(data.columns)
                        x=input('Enater x-axis column name:')
                        y=input('Enter y-axis column name:')
                        print('Generating Histogram...')
                        self.view=sns.histplot(x=x,y=y,data=data)
                        print('Histogram displayed successfully')
                        plt.show()
                        break
                    
                    case 7:#go back
                        break
                    case _:
                        print("Invalid choice ")
        except Exception as e:
            print(e)

