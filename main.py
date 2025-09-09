# This entrypoint file to be used in development. Start by reading README.md
import demographic_data_analyzer
from unittest import main
# Q1
df.head()
df['race']
df.shape
df.info()
df['race'].describe()

# Q2
df.loc[df['race']=='White'].shape[0]
df['race'].unique()
race_count = df['race'].value_counts()
type(race_count)


# Q3
df['age']
df['sex'].unique()
df.loc[df['sex']=='Male','age'].mean()

# Q4
df.head()
df.info()
df['education'].unique()
(df['education']=='Bachelors').value_counts()
(df['education']=='Bachelors').mean()
(df['education']=='Bachelors').mean()*100

#Q5

((df['education']=='Bachelors').mean()+(df['education']=='Masters').mean()+(df['education']=='Doctorate').mean())*100

df.info()

(((df['education']=='Bachelors') & (df['salary']=='>50K')).mean() + ((df['education']=='Masters') & (df['salary']=='>50K')).mean() + ((df['education']=='Doctorate') & (df['salary']=='>50K')).mean())*100

X = (df['education']=='Bachelors') | (df['education']=='Masters') | (df['education']=='Doctorate')

X

(df[X]['salary']=='>50K').mean()*100

(df[(df['education']=='Bachelors') | (df['education']=='Masters') | (df['education']=='Doctorate')]['salary']=='>50K').mean()*100



df.loc[(df['education']=='Bachelors') & (df['salary']=='>50K')].mean()

# Q6
Y = (df['education']!='Bachelors') & (df['education']=='Masters') & (df['education']!='Doctorate')
Y
(df[Y]['salary']=='>50K').mean()*100


# Q7
df

df['hours-per-week'].min()

# Q8

((df['hours-per-week'] == 1) & (df['salary']=='>50K')).mean()*100

D = df['hours-per-week'] == 1
D

(df[D]['salary']=='>50K').value_counts()

(df[df['hours-per-week'] == 1]['salary']=='>50K').value_counts()


# Q9
df.info()
(df['salary']=='>50K').value_counts('')

(df['salary']=='>50K')
X = df[df['salary']=='>50K']['native-country'].value_counts().sum()
X
Y = df[df['salary']=='>50K']['native-country'].value_counts().max()
Y


X = df['native-country'].value_counts()
X
Y = df[df['salary']=='>50K']['native-country'].value_counts()
Y
((Y/X)*100)

((Y/X)*100).sort_values(ascending=False).head(1)

# Q10

df.info()

X = df['salary']=='>50K'
Y = df['native-country']=='India'
Z = df[X & Y]

df[(df['salary']=='>50K') & (df['native-country']=='India')]
(df[(df['salary']=='>50K') & (df['native-country']=='India')])['occupation'].value_counts().head(1)

Z['occupation'].value_counts()
Z['occupation'].value_counts().head(1)




# Test your function by calling it here
demographic_data_analyzer.calculate_demographic_data()

# Run unit tests automatically
main(module='test_module', exit=False)