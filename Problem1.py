import pandas as pd

def calculate_special_bonus(employees: pd.DataFrame) -> pd.DataFrame:
    result = []
    for i in range(len(employees)):
        e_id = employees['employee_id'][i]
        name = employees['name'][i]
        salary = employees['salary'][i]  

        if (e_id % 2 !=0)  and (name[0]!='M'):
            result.append([e_id, employees['salary'][i]])
        else:
            result.append([e_id, 0])
    return pd.DataFrame(result, columns = ['employee_id','bonus']).sort_values(by = ['employee_id'])