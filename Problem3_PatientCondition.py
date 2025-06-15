import pandas as pd

#Soln 1 Using str functions
def find_patients(patients: pd.DataFrame) -> pd.DataFrame:
    df=patients[(patients['conditions'].str.startswith('DIAB1'))|(patients['conditions'].str.contains(' DIAB1'))]
    return pd.DataFrame(df)

#soln 2 Using Loop
    result=[]
    for i in range(len(patients)):
        p_id=patients['patient_id'][i]
        p_name=patients['patient_name'][i]
        condns=patients['conditions'][i]
        for condn in condns.split():
            if condn.str.startswith('DIAB1'):
                result.append([p_id,p_name,condns])
                break
    return pd.DataFrame(result,columns=['patient_id','patient_name','conditions'])
