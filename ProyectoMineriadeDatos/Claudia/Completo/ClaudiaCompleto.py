import pandas as pd
import re

# Cargar archivos Excel de Claudia
try:
    df_negativa = pd.read_excel("Palabras_Negativas.xlsx")
    df_positiva = pd.read_excel("Palabras_Positivas.xlsx")
    df_tweets = pd.read_excel("TweetsClaudiaCompleto.xlsx")

    # Convertir el texto a minúsculas y eliminar caracteres no alfabéticos mediante expresiones regulares
    df_tweets['tweets_limpios'] = df_tweets['tweets limpios'].apply(lambda x: re.sub(r'[^a-zA-Z\s]', '', x.lower()))

    # Aquí puedes realizar operaciones o análisis con los DataFrames cargados si lo deseas

    # Ejemplo de operación: imprimir las primeras filas de cada DataFrame
    print("Primeras filas de BibliotecaFinalNegativa.xlsx:")
    print(df_negativa.head())

    print("\nPrimeras filas de BibliotecaFinalPositiva.xlsx:")
    print(df_positiva.head())

    print("\nPrimeras filas de Sb_tweets_limpios.xlsx:")
    print(df_tweets.head())


except FileNotFoundError:
    print("No se pudo encontrar uno o más archivos. Asegúrate de que los nombres de los archivos sean correctos y que estén en el directorio actual.")
except Exception as e:
    print("Ocurrió un error al cargar los archivos:", e)

# Definición de palabras positivas y negativas iniciales
palabras_positivas = ['apoyo', 'vamos', 'ganar', 'contigo', 'seguridad', 'bendiciones', 'confianza', 'fuerza', 'arriba',
    'ganadora', 'buena', 'mejor', 'chingon', 'arriba', 'vencedora', 'futura presidenta', 'futura presidente',
    'preferencia', 'futuro', 'bueno', 'juntos', 'trabajo', 'cambio', 'bienestar', 'ayuda', 'esperanza',
    'construyendo', 'transformacion', 'capaz', 'justa', 'diplomatica', 'cientifica', 'ingeniera', 'humilde',
    'bravo', 'con todo', '100', 'vencedores', 'vencedora', 'inteligente', 'mejor opcion',
    'respetar', 'proceso', 'Líderes', 'apoyar', 'Esperanza', 'gana', 'Apoyo', 'Bien', 'ganarse', 'Transformación',
    'Ganas', 'Feliz', 'amor', 'top', 'Valiente', 'lider', 'visionaria', 'visionario', 'comprometido', 'eficaz',
    'dedicado', 'valiente', 'justo', 'honesto', 'comunicativo', 'persuasivo', 'carismatico', 'carismatica',
    'comunicativa', 'honesta', 'responsable', 'respetuoso', 'transparente', 'determinada', 'detererminado',
    'inclusivo', 'inclusiva', 'diplomatico', 'audaz', 'innovador', 'emprendedor', 'apasionada', 'prudente',
    'apasionado', 'decidida', 'decidido', 'tenaz', 'modesto', 'modesta', 'sagaz', 'familiar', 'mayor', 'creado',
    'empleo', 'festejar', 'crear', 'bien', 'propósito', 'trabajando', 'desarmar', 'proponen', 'defensores',
    'soberanía', 'ALEGRÍA', 'CAMBIO', 'progreso', 'apoyan', 'Protección', 'iniciativa', 'defender', 'servir',
    'Poder', 'vida', 'protagonista', 'Respaldo', 'promueven', 'gracias', 'Bienvenido', 'inversión', 'titular',
    'apoyando', 'Gracias', 'perfecta', 'ley', 'ideal', 'felices', 'Amigos', 'derecho', 'rescatar', 'protege',
    'joya', 'esencial', 'fuerte', 'familia', 'APOYANDO', 'gusta', 'poder', 'Respeto'
]


palabras_negativas = arreglo_palabras = [
    'denunciaron', 'robo', 'Insatisfacción',
    'vividora', 'tristeza', 'Rechazo', 'estupida', 'pendeja', 'babosa', 'idiota', 'perro', 'perra', 'ratera',
    'lamebotas', 'gata', 'verga', 'argüendera', 'fodonga', 'mamona', 'mitotera', 'pinche', 'chingada', 'amarrete',
    'cascado', 'chocha', 'huevos', 'pendejear', 'pendejos', 'perdedora', 'basura', 'asquerosa', 'cobarde', 'ridicula',
    'dientona', 'flaca', 'ladilla', 'gusana', 'adefesio', 'analfabeta', 'boba', 'zorra', 'creida', 'imbecil', 'chencha',
    'subnormal', 'cabrona', 'Narcos', 'burla', 'burra', 'ratero', 'malandro', 'malandra', 'creido', 'chencho', 'pendejo',
    'putizima', 'mentiroso', 'mentirosa', 'desgraciado', 'desgraciada', 'racista', 'clasista', 'presumida', 'mamada',
    'mamadas', 'fea', 'feo', 'horrible', 'asno', 'rateros', 'idioacia', 'mantecato', 'mantecata', 'mazacote',
    'convenciera', 'convenenciero', 'convenecieros', 'traidores', 'traidora', 'traidor', 'payaso', 'payasa',
    'conservador', 'infames', 'miserable', 'jodido', 'jodida', 'empobresida', 'empobresido', 'petulante', 'acusada',
    'violar', 'encubrir', 'ocultar', 'corrupción', 'menos', 'afectados', 'duda', 'ignorancia', 'condena', 'Traiciona',
    'secta', 'AMAFIADOS', 'limitar', 'denuncian', 'aburrida', 'presumido', 'destruyendo', 'cobardía', 'autoritarios', 'mal',
    'traicionado', 'desmedida', 'castigo', 'robándole', 'denunciando', 'riesgo', 'enemiga', 'retroceder', 'prepotencia',
    'mata', 'golpes', 'pierde', 'COLUDIDOS', 'corruptos', 'malversaron', 'estúpida', 'coludido', 'violador', 'ataque',
    'mercenarios', 'oponen', 'amenazan', 'violencia', 'pobre', 'indefenso', 'queja', 'narco', 'peligro', 'desaparecer',
    'burro', 'criticar', 'deplorable', 'infamia', 'mierdero', 'mentir', 'violó', 'miedo', 'mataron', 'delincuentes',
    'transa', 'baleado', 'INUTIL', 'incapaz', 'desgracia', 'TONTA', 'expulsado', 'Loco', 'amenaza', 'insultos', 'abucheos',
    'decline', 'Balacera', 'dudas', 'ratas', 'daño', 'muerte', 'corrupta', 'inseguridad', 'crisis', 'hambre', 'ratota',
    'triste', 'provocación', 'perder', 'hartos', 'Culpable', 'crimen'
]

df_negativa["conteo"].fillna(0, inplace=True)
df_positiva["conteo"].fillna(0, inplace=True)

for index, row in df_tweets.iterrows():

  tweet_text = row["tweets limpios"]

  palabras = tweet_text.split()

  for palabra in palabras:
    if palabra in df_negativa["palabra"].values:
      palabras_negativas.append(palabra)
      #df_negativa.loc[df_negativa["palabra"] == palabra, "conteo"] += 1

    if palabra in df_positiva["palabra"].values:
      palabras_positivas.append(palabra)
      #df_positiva.loc[df_positiva["palabra"] == palabra, "conteo"] += 1

print("Primeras filas de BibliotecaFinalNegativa.xlsx:")
print(palabras_negativas)

print("\nPrimeras filas de BibliotecaFinalPositiva.xlsx:")
print(palabras_positivas)

import pandas as pd

# Eliminar palabras repetidas de las listas y contar las ocurrencias
palabras_positivas_sin_repetir = list(set(palabras_positivas))
palabras_negativas_sin_repetir = list(set(palabras_negativas))

conteo_palabras_positivas = {palabra: palabras_positivas.count(palabra) for palabra in palabras_positivas_sin_repetir}
conteo_palabras_negativas = {palabra: palabras_negativas.count(palabra) for palabra in palabras_negativas_sin_repetir}

# Crear DataFrames para las palabras positivas y negativas actualizadas con el conteo
df_palabras_positivas_actualizadas = pd.DataFrame({'palabra': list(conteo_palabras_positivas.keys()), 'conteo': list(conteo_palabras_positivas.values())})
df_palabras_negativas_actualizadas = pd.DataFrame({'palabra': list(conteo_palabras_negativas.keys()), 'conteo': list(conteo_palabras_negativas.values())})

# Imprimir los DataFrames
print("DataFrame de palabras positivas actualizadas:")
print(df_palabras_positivas_actualizadas)

print("\nDataFrame de palabras negativas actualizadas:")
print(df_palabras_negativas_actualizadas)

# Iterar sobre cada fila del DataFrame
for index, row in df_tweets.iterrows():
    # Obtener el texto del tweet de la columna "texto"
    tweet_text = row["tweets limpios"]

    # Dividir el texto en palabras
    palabras = tweet_text.split()

    # Iterar sobre cada palabra
    for palabra in palabras:
        print(palabra)

df_negativa["conteo"].fillna(0, inplace=True)
df_positiva["conteo"].fillna(0, inplace=True)

for index, row in df_tweets.iterrows():

  tweet_text = row["tweets limpios"] #checar

  palabras = tweet_text.split()

  for palabra in palabras:
    if palabra in df_negativa["palabra"].values:
      df_palabras_negativas_actualizadas.loc[df_palabras_negativas_actualizadas["palabra"] == palabra, "conteo"] += 1

    if palabra in df_positiva["palabra"].values:
      df_palabras_positivas_actualizadas.loc[df_palabras_positivas_actualizadas["palabra"] == palabra, "conteo"] += 1

print("Primeras filas de BibliotecaFinalNegativa.xlsx:")
print(df_palabras_negativas_actualizadas)

print("\nPrimeras filas de BibliotecaFinalPositiva.xlsx:")
print(df_palabras_positivas_actualizadas)

# Guardar los DataFrames actualizados en archivos Excel
#df_palabras_positivas_actualizadas.to_excel("palabras_positivasClaudiaCompleto_conteo.xlsx", index=False)
#df_palabras_negativas_actualizadas.to_excel("palabras_negativasClaudiaCompleto_conteo.xlsx", index=False)

import matplotlib.pyplot as plt

df_positiva_filtrado = df_palabras_positivas_actualizadas[df_palabras_positivas_actualizadas["conteo"] > 0]

df_negativa_filtrado = df_palabras_negativas_actualizadas[df_palabras_negativas_actualizadas["conteo"] > 0]

df_positiva_filtrado = df_positiva_filtrado.sort_values(by="conteo", ascending=False)
df_negativa_filtrado = df_negativa_filtrado.sort_values(by="conteo", ascending=False)

top_palabras_positivas = df_positiva_filtrado.head(10)
top_palabras_negativas = df_negativa_filtrado.head(10)

fig, axs = plt.subplots(2, 1, figsize=(10, 12))

axs[0].barh(top_palabras_positivas["palabra"], top_palabras_positivas["conteo"], color='green')
axs[0].set_title('Palabras más comunes en df_positiva')
axs[0].set_xlabel('conteo')
axs[0].set_ylabel('palabra')

axs[1].barh(top_palabras_negativas["palabra"], top_palabras_negativas["conteo"], color='red')
axs[1].set_title('Palabras más comunes en df_negativa')
axs[1].set_xlabel('conteo')
axs[1].set_ylabel('palabra')

plt.tight_layout()

plt.show()

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB

# Crear una nueva columna "sentimiento" en el DataFrame y asignar manualmente etiquetas positivas y negativas
df_tweets['sentimiento'] = 'neutral'  # Asignar un valor predeterminado a todos los tweets
# Etiquetar como positivos los tweets que contienen palabras positivas
for palabra in palabras_positivas:
    df_tweets.loc[df_tweets['tweets limpios'].str.contains(palabra), 'sentimiento'] = 'positivo'

# Etiquetar como negativos los tweets que contienen palabras negativas
for palabra in palabras_negativas:
    df_tweets.loc[df_tweets['tweets limpios'].str.contains(palabra), 'sentimiento'] = 'negativo'

# Verificar los primeros tweets con sus etiquetas de sentimiento
print(df_tweets)

# Preprocesamiento de texto y creación de matriz de términos de documentos
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(df_tweets['tweets limpios'])
y = df_tweets['sentimiento']

# División de datos en entrenamiento y prueba
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Inicializar y entrenar el clasificador Naive Bayes multinomial
classifier = MultinomialNB()
classifier.fit(X_train, y_train)

# Evaluación del clasificador
accuracy = classifier.score(X_test, y_test)
print("Exactitud del clasificador:", accuracy)

# Puedes devolver el clasificador si lo necesitas en otro lugar del código
# return classifier

import matplotlib.pyplot as plt

# Contar la cantidad de tweets por cada etiqueta de sentimiento
sentimiento_counts = df_tweets['sentimiento'].value_counts()

# Obtener los nombres de las etiquetas y sus conteos
etiquetas = sentimiento_counts.index
conteos = sentimiento_counts.values

# Crear el gráfico de barras
plt.figure(figsize=(8, 6))
plt.bar(etiquetas, conteos, color=['blue', 'green', 'red'])
plt.xlabel('Sentimiento')
plt.ylabel('Cantidad de Tweets')
plt.title('Distribución de Sentimientos en los Tweets')
plt.show()

from sklearn.manifold import TSNE

# Reducción de dimensionalidad con t-SNE
tsne = TSNE(n_components=2, random_state=42)
X_tsne = tsne.fit_transform(X.toarray())

# Crear el gráfico de dispersión
plt.figure(figsize=(10, 8))
colors = {'positivo': 'green', 'negativo': 'red', 'neutral': 'blue'}
for sentimiento, color in colors.items():
    indices = df_tweets['sentimiento'] == sentimiento
    plt.scatter(X_tsne[indices, 0], X_tsne[indices, 1], c=color, label=sentimiento, alpha=0.5)
plt.xlabel('Dimensión 1 (t-SNE)')
plt.ylabel('Dimensión 2 (t-SNE)')
plt.title('Distribución de Sentimientos en los Tweets (t-SNE)')
plt.legend()
plt.show()

from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Realizar predicciones y calcular la precisión
predictions = classifier.predict(X_test)
accuracy = accuracy_score(y_test, predictions)
print("Exactitud del clasificador:", accuracy)

# Calcular la matriz de confusión y el reporte de clasificación
confusion_mat = confusion_matrix(y_test, predictions)
print("\nMatriz de confusión:")
print(confusion_mat)

class_report = classification_report(y_test, predictions)
print("\nReporte de clasificación:")
print(class_report)

from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.model_selection import GridSearchCV
from sklearn.naive_bayes import MultinomialNB

def ajustar_modelo(X_train, y_train):
    # Definir los parámetros a ajustar
    parametros = {'alpha': [0.5, 1.0, 1.5]}
    # Inicializar el clasificador y realizar la búsqueda en la cuadrícula
    classifier = MultinomialNB()
    grid_search = GridSearchCV(classifier, parametros, cv=5, scoring='accuracy')
    grid_search.fit(X_train, y_train)
    # Seleccionar el mejor clasificador encontrado
    best_classifier = grid_search.best_estimator_
    return best_classifier

# Ajustar el modelo
best_classifier = ajustar_modelo(X_train, y_train)

# Realizar predicciones y calcular la precisión
predictions = best_classifier.predict(X_test)
accuracy = accuracy_score(y_test, predictions)
print("Exactitud del clasificador:", accuracy)

# Calcular la matriz de confusión y el reporte de clasificación
confusion_mat = confusion_matrix(y_test, predictions)
print("\nMatriz de confusión:")
print(confusion_mat)

class_report = classification_report(y_test, predictions)
print("\nReporte de clasificación:")
print(class_report)

import numpy as np
import itertools

# Imprimir la matriz de confusión utilizando matplotlib
plt.figure(figsize=(8, 6))
plt.imshow(confusion_mat, interpolation='nearest', cmap=plt.cm.Blues)
plt.title('Matriz de Confusión')
plt.colorbar()

tick_marks = np.arange(len(np.unique(y_test)))
plt.xticks(tick_marks, np.unique(y_test))
plt.yticks(tick_marks, np.unique(y_test))

thresh = confusion_mat.max() / 2.
for i, j in itertools.product(range(confusion_mat.shape[0]), range(confusion_mat.shape[1])):
    plt.text(j, i, format(confusion_mat[i, j], 'd'),
             horizontalalignment="center",
             color="white" if confusion_mat[i, j] > thresh else "black")

plt.tight_layout()
plt.ylabel('Etiqueta verdadera')
plt.xlabel('Etiqueta predicha')
plt.show()

class_report = classification_report(y_test, predictions)
print("\nReporte de clasificación:")
print(class_report)