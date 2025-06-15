import pandas as pd

#Sol1: Using Capitalize
def fix_names(users: pd.DataFrame) -> pd.DataFrame:
    users['name']=users['name'].str.capitalize()
    return users.sort_values(by='user_id')

#soln2: Using upper,lower
    users['name']=users['name'].str[0].str.upper()+users['name'].str[1:].str.lower()
    return users.sort_values(by='user_id')