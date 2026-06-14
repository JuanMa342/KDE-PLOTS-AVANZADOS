import matplotlib.pyplot as plt
import seaborn as sns
import scipy as sp

# Traemos el Data Set 'tips' de Seaborn
tips =sns.load_dataset('tips')
print(tips)

# Ejemplo 3: Creamos un gráfico KDE acumulativo utilizando "cumulative=True"
# Ejemplo 3: KDE Acumulativo
plt.figure(figsize=(10,6))
sns.kdeplot(tips['total_bill'],shade=True,color='skyblue',cumulative=True)
plt.title('Estimación de Densidad Acumulativa del Total de la Cuenta')
plt.xlabel('Total de la Cuenta ($)')
plt.ylabel('Densidad Acumulada')
plt.show()