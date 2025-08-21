import numpy as np

def calculate(lista):
	if len(lista) != 9:
		raise ValueError("A lista deve conter nove números.")

	matriz = np.array(lista).reshape(3, 3)

	results = {
		'Média': [
			np.round(np.mean(matriz, axis=0), 2).tolist(),
			np.round(np.mean(matriz, axis=1), 2).tolist(),
			np.round(np.mean(matriz), 2).tolist()
		],
		'Variância': [
			np.round(np.var(matriz, axis=0), 2).tolist(),
			np.round(np.var(matriz, axis=1), 2).tolist(),
			np.round(np.var(matriz), 2).tolist()
		],
		'Desvio Padrão': [
			np.round(np.std(matriz, axis=0), 2).tolist(),
			np.round(np.std(matriz, axis=1), 2).tolist(),
			np.round(np.std(matriz), 2).tolist()
		],
		'Máximo': [
			np.max(matriz, axis=0).tolist(),
			np.max(matriz, axis=1).tolist(),
			np.max(matriz).tolist()
		],
		'Mínimo': [
			np.min(matriz, axis=0).tolist(),
			np.min(matriz, axis=1).tolist(),
			np.min(matriz).tolist()
		],
		'Soma': [
			np.sum(matriz, axis=0).tolist(),
			np.sum(matriz, axis=1).tolist(),
			np.sum(matriz).tolist()
		]
	}

	return results, matriz