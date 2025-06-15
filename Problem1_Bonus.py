import pandas as pd

#Soln1 : Using Loop
def calculate_special_bonus(employees: pd.DataFrame) -> pd.DataFrame:
    result=[]
    for i in range(len(employees)):
        salary=employees['salary'][i]
        id=employees['employee_id'][i]
        name=employees['name'][i]
        if (id %2 !=0)and (name[0]!='M'):
            bonus=salary
        else:
            bonus=0
        result.append([id,bonus])
    return pd.DataFrame(result,columns=['employee_id','bonus']).sort_values(by='employee_id')
    
#Soln2 Using where
    employees['bonus']=employees['salary'].where((employees['employee_id']%2!=0) & (~employees['name'].str.startswith('M')),0)
    return employees[['employee_id','bonus']].sort_values(by='employee_id')