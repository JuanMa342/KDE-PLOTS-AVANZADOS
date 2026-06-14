import matplotlib.pyplot as plt
import seaborn as sns
import scipy as sp

# Traemos el Data Set 'tips' de Seaborn
tips =sns.load_dataset('tips')
print(tips)

# Ejemplo 2: Ajustamos el ancho de banda con "bw_adjust=0.5" para obtener una estimación más detallada
# Ejemplo 2: Ajuste del Ancho de Banda (bw_adjust)
plt.figure(figsize=(10,6))
sns.kdeplot(tips['total_bill'],shade=True,color='skyblue',bw_adjust=0.5)
plt.title('KDE del Total de la cuenta con Ancho de Banda Ajustado')
plt.xlabel('Total de la Cuenta ($)')
plt.ylabel('Densidad')
plt.show()