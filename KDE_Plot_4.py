import matplotlib.pyplot as plt
import seaborn as sns
import scipy as sp

# Traemos el Data Set 'tips' de Seaborn
tips =sns.load_dataset('tips')
print(tips)

# Ejemplo 3: Creamos un gráfico KDE bivariado para visualizar la relación entre "total_bill" y "tip" con sombreado y un mapa de coor "Blues"
# Ejemplo 4: KDE Bivariado
plt.figure(figsize=(10,6))
sns.kdeplot(x=tips['total_bill'],y=tips['tip'],cmap='Blues',shade=True)
plt.title('Estimación de Densidad Bivariada del Total de la Cuenta y Propinas')
plt.xlabel('Total de la Cuenta ($)')
plt.ylabel('Propina ($)')
plt.show()

print('''
La librería SEABORN (sns) crea gráficos partiendo de la librería MATPLOTLIB.PYPLOT (plt); por lo que 
los gráficos Siempre los crea la librería MATPLOTLIB.PYPLOT (plt) y SEABORN se le añade debajo de 
"plt.figure()" para mejorar esos gráficos propios de la librería MATPLOTLIB.PYPLOT.
''')