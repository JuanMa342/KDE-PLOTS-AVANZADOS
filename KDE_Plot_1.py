import matplotlib.pyplot as plt
import seaborn as sns
import scipy as sp

# Traemos el Data Set 'tips' de Seaborn
tips =sns.load_dataset('tips')
print(tips)

# Ejemplo 1: Creamos un gráfico KDE básico para la variable "total_bill", con sombreado (shade=True) y color 'skyblue'
# Ejemplo 1: KDE básico

plt.figure(figsize=(10,6))
sns.kdeplot(tips['total_bill'],shade=True,color='skyblue')
plt.title('Estimación de Densidad del Núcleo (KDE) del Total de la cuenta')
plt.xlabel('Total de la Cuenta ($)')
plt.ylabel('Densidad')
plt.show()