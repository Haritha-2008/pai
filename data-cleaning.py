# Copy dataset
df_clean = df.copy()

# Drop unnecessary columns
df_clean.drop(['Name', 'Ticket', 'Cabin'], axis=1, inplace=True)

# Fill missing values
df_clean['Age'].fillna(df_clean['Age'].mean(), inplace=True)
df_clean['Embarked'].fillna(df_clean['Embarked'].mode()[0], inplace=True)

print(df_clean.isnull().sum())