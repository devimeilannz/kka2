import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('nilai_siswa.csv')

print("\n INFORMASI DATASET ")
print(data.info())

print("\n 5 DATA PERTAMA ")
print(data.head())

print("\n STATISTIK DESKRIPTIF ")
print(data.describe())

print("\n NILAI STATISTIK ")
print("Rata-rata :", data['Nilai'].mean())
print("Median    :", data['Nilai'].median())
print("Modus     :", data['Nilai'].mode()[0])

print("\n DATA MATA PELAJARAN: MATEMATIKA ")
print(data[data['Matpel'] == 'Matematika'])

print("\n DATA MATA PELAJARAN: BAHASA INDONESIA ")
print(data[data['Matpel'] == 'Bahasa Indonesia'])

print("\n DATA MATA PELAJARAN: BAHASA INGGRIS ")
print(data[data['Matpel'] == 'Bahasa Inggris'])

print("\n DATA MATA PELAJARAN: FISIKA ")
print(data[data['Matpel'] == 'Fisika'])

print("\n DATA MATA PELAJARAN: PRODUKTIF ")
print(data[data['Matpel'] == 'Produktif'])

print("\n NILAI MAKSIMUM & MINIMUM PER MATA PELAJARAN ")
print(data.groupby('Matpel')['Nilai'].agg(['max', 'min']))

rata = data.groupby('Matpel')['Nilai'].mean()
rata.plot(kind='bar')
plt.title('Rata-Rata Nilai per Mata Pelajaran')
plt.xlabel('Mata Pelajaran')
plt.ylabel('Nilai Rata-Rata')
plt.show()

print("\n BOXPLOT SEBARAN NILAI ")
sns.boxplot(x='Matpel', y='Nilai', data=data)
plt.title('Sebaran Nilai per Mata Pelajaran')
plt.xlabel('Mata Pelajaran')
plt.ylabel('Nilai')
plt.show()
