import pandas as pd
import sys

def run():
    df_v = pd.read_csv('../data/raw/entrenamiento/ventas.csv')
    df_c = pd.read_csv('../data/raw/entrenamiento/competencia.csv')
    
    with open('qc_report.txt', 'w', encoding='utf-8') as f:
        # Save output
        sys.stdout = f
        print('---VENTAS---')
        df_v.info()
        print('Nulos:')
        print(df_v.isnull().sum())
        print('Duplicados:', df_v.duplicated().sum())
        print('Desc:')
        print(df_v.describe(include='all'))
        
        print('\n---COMPETENCIA---')
        df_c.info()
        print('Nulos:')
        print(df_c.isnull().sum())
        print('Duplicados:', df_c.duplicated().sum())
        print('Desc:')
        print(df_c.describe(include='all'))

if __name__ == '__main__':
    run()
