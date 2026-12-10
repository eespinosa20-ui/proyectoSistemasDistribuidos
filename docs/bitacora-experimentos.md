# Bitácora de experimentos

Registro automático. Las ejecuciones fuera del benchmark no se clasifican como experimentos propios académicos.

## Entrenamiento individual (1466bed6751aaef3f4a75f42c63c0aeb3c30902d8a839c662a28f14f65b01322)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `nuscenes-mini-ce094cf8e7333066f3087cf9cf4b8a9fa5cdd}bee35fd9d188d25e0c486479732`
- Particiones y categorías: sin manifiesto asociado.
- `linear_regression`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| c9863e857f41cdd86badcba1b261f72d1b40568544a87da00cd30f2d1132badc | linear_regression | COMPLETED | Nuevo | 42 | {} | edb1a7fc5a0c-a355069c | {"r2": -1.377568244934082, "rmse": 149.94475545179964} | {"r2": -0.11816644668579102, "rmse": 190.05319978890122} | 2.396 s | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| c9863e857f41cdd86badcba1b261f72d1b40568544a87da00cd30f2d1132badc | 1 | edb1a7fc5a0c-a355069c | COMPLETED | 0.426 s |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Grid search (037a3f94718b9409bf4f6f5905559b822ab0b604972198bcddcc09fdc6ab1e57)

Estado: **COMPLETED**

### Objetivo

Comparar el desempeño al variar `alpha`, con el mismo modelo, datos y semilla.

### Hipótesis

Sin hipótesis previa registrada. **Interpretación retrospectiva.** El desempeño puede variar al cambiar `alpha`.

### Modelo y datos

- Versión de datos: `nuscenes-mini-ce094cf8e7333066f3087cf9cf4b8a9fa5cddbee35fd9d188d25e0c486479732`
- Dataset: v1.0-mini
- Categorías: vehiculo, peaton, otros
- train (6 escenas): 2fc3753772e241f2ab2cd16a784cc680, 325cef682f064c55a255f2625c533b75, 6f83169d067343658251f72e1dd17dbc, bebf5f5b2a674631ab5c88fd1aa9e87a, c5224b9b454b4ded9b5d2d2634bbda8a, cc8c0bf57f984915a77078b10eb33198
- val (2 escenas): d25718445d89453381c659b9c8734939, de7d80a1f5fb4c3e82ce8a4f213b450a
- test (2 escenas): e233467e827140efa4b42d2b4c435855, fcbccedd61424f1b85dcbf8f897f9754
- `linear_regression`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| f88e87410228453e37a2a677ba994c576c4701d34dc168a8a5a9722b36b11f67 | linear_regression | COMPLETED | Nuevo | 123 | {"alpha": 0.01} | ab4d26122ef8-29e5d00c | {"r2": -1.3780736923217773, "rmse": 149.96069146404665} | {"r2": -0.11831951141357422, "rmse": 190.0662199570192} | 10.302 s | — |
| 0864a46ee47a1522df1778017c4610d4aafb048f5a896dc6004502635a5b640c | linear_regression | COMPLETED | Nuevo | 123 | {"alpha": 0.1} | e742a051c2cd-2e2c4787 | {"r2": -1.3780288696289062, "rmse": 149.95927832665106} | {"r2": -0.11830580234527588, "rmse": 190.06504848669573} | 4.167 s | — |
| a1000deb710ee69414b18b760a294c287f31ac7b45f50c9c3ff649acd61e260a | linear_regression | COMPLETED | Nuevo | 123 | {"alpha": 1} | ab4d26122ef8-29e5d00c | {"r2": -1.377573013305664, "rmse": 149.94491175928576} | {"r2": -0.11816716194152832, "rmse": 190.05327172598214} | 10.338 s | — |
| cd2dca01eed8e450411951c543d5dbcf78bf3ab8250b2e6d3866f962b5b0d181 | linear_regression | COMPLETED | Nuevo | 123 | {"alpha": 10} | edb1a7fc5a0c-a355069c | {"r2": -1.3730554580688477, "rmse": 149.8023828457011} | {"r2": -0.11679434776306152, "rmse": 189.93656424580286} | 3.041 s | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| f88e87410228453e37a2a677ba994c576c4701d34dc168a8a5a9722b36b11f67 | 1 | ab4d26122ef8-29e5d00c | COMPLETED | 0.995 s |
| 0864a46ee47a1522df1778017c4610d4aafb048f5a896dc6004502635a5b640c | 1 | e742a051c2cd-2e2c4787 | COMPLETED | 0.516 s |
| a1000deb710ee69414b18b760a294c287f31ac7b45f50c9c3ff649acd61e260a | 1 | ab4d26122ef8-29e5d00c | COMPLETED | 1.017 s |
| cd2dca01eed8e450411951c543d5dbcf78bf3ab8250b2e6d3866f962b5b0d181 | 1 | edb1a7fc5a0c-a355069c | COMPLETED | 0.849 s |

### Conclusión

**Borrador automático.** En `val`, el mejor rmse observado fue 149.802 con `alpha` = 10. En `test`, el mejor rmse observado fue 189.937 con `alpha` = 10. La comparación se limita a la semilla y los datos registrados.

## Grid search (6cd97e04dd6de241a3a340650ee7361e8c641520c5b3c8486fb9c61ccba44644)

Estado: **COMPLETED**

### Objetivo

Comparar el desempeño al variar `alpha`, con el mismo modelo, datos y semilla.

### Hipótesis

Sin hipótesis previa registrada. **Interpretación retrospectiva.** El desempeño puede variar al cambiar `alpha`.

### Modelo y datos

- Versión de datos: `nuscenes-mini-ce094cf8e7333066f3087cf9cf4b8a9fa5cddbee35fd9d188d25e0c486479732`
- Dataset: v1.0-mini
- Categorías: vehiculo, peaton, otros
- train (6 escenas): 2fc3753772e241f2ab2cd16a784cc680, 325cef682f064c55a255f2625c533b75, 6f83169d067343658251f72e1dd17dbc, bebf5f5b2a674631ab5c88fd1aa9e87a, c5224b9b454b4ded9b5d2d2634bbda8a, cc8c0bf57f984915a77078b10eb33198
- val (2 escenas): d25718445d89453381c659b9c8734939, de7d80a1f5fb4c3e82ce8a4f213b450a
- test (2 escenas): e233467e827140efa4b42d2b4c435855, fcbccedd61424f1b85dcbf8f897f9754
- `linear_regression`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 5a678d4795c714250407b3114613e2841c16cf691939459a932cd8e0fc9fcfea | linear_regression | COMPLETED | Nuevo | 105 | {"alpha": 0.01} | e742a051c2cd-2e2c4787 | {"r2": -1.3780741691589355, "rmse": 149.96071100041502} | {"r2": -0.11831963062286377, "rmse": 190.0662199570192} | 2.946 s | — |
| 8b7448041040fb1d7eadb014371a78c08f72a5a648b0c03c5400d9d455cc7ac5 | linear_regression | COMPLETED | Nuevo | 105 | {"alpha": 0.1} | ab4d26122ef8-29e5d00c | {"r2": -1.3780276775360107, "rmse": 149.95923925353847} | {"r2": -0.11830568313598633, "rmse": 190.06503821060832} | 6.823 s | — |
| 379126dd7cdfa44d35f43b4838e939331513f13cf5d706c85dd53a2e3e2ceddc | linear_regression | COMPLETED | Nuevo | 105 | {"alpha": 1} | edb1a7fc5a0c-da1587f6 | {"r2": -1.377568244934082, "rmse": 149.94475545179964} | {"r2": -0.11816644668579102, "rmse": 190.05319978890122} | 2.433 s | — |
| 27b89cbfbfaa70a5885182021610d6655ec0912d58d35beb9880d09db34dc78b | linear_regression | COMPLETED | Nuevo | 105 | {"alpha": 10} | e742a051c2cd-2e2c4787 | {"r2": -1.3730616569519043, "rmse": 149.80257841572686} | {"r2": -0.11679518222808838, "rmse": 189.93663622705864} | 2.986 s | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 5a678d4795c714250407b3114613e2841c16cf691939459a932cd8e0fc9fcfea | 1 | e742a051c2cd-2e2c4787 | COMPLETED | 0.562 s |
| 8b7448041040fb1d7eadb014371a78c08f72a5a648b0c03c5400d9d455cc7ac5 | 1 | ab4d26122ef8-29e5d00c | COMPLETED | 0.619 s |
| 379126dd7cdfa44d35f43b4838e939331513f13cf5d706c85dd53a2e3e2ceddc | 1 | edb1a7fc5a0c-da1587f6 | COMPLETED | 0.444 s |
| 27b89cbfbfaa70a5885182021610d6655ec0912d58d35beb9880d09db34dc78b | 1 | e742a051c2cd-2e2c4787 | COMPLETED | 0.557 s |

### Conclusión

**Borrador automático.** En `val`, el mejor rmse observado fue 149.803 con `alpha` = 10. En `test`, el mejor rmse observado fue 189.937 con `alpha` = 10. La comparación se limita a la semilla y los datos registrados.

## Entrenamiento individual (6651f4e377ed17058941499decd11cc273bf72ad8fa7335a8e06872e829e76a2)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `nuscenes-mini-ce094cf8e7333066f3087cf9cf4b8a9fa5cddbee35fd9d188d25e0c486479732`
- Dataset: v1.0-mini
- Categorías: vehiculo, peaton, otros
- train (6 escenas): 2fc3753772e241f2ab2cd16a784cc680, 325cef682f064c55a255f2625c533b75, 6f83169d067343658251f72e1dd17dbc, bebf5f5b2a674631ab5c88fd1aa9e87a, c5224b9b454b4ded9b5d2d2634bbda8a, cc8c0bf57f984915a77078b10eb33198
- val (2 escenas): d25718445d89453381c659b9c8734939, de7d80a1f5fb4c3e82ce8a4f213b450a
- test (2 escenas): e233467e827140efa4b42d2b4c435855, fcbccedd61424f1b85dcbf8f897f9754
- `cnn`: Recortes RGB redimensionados al tamaño del modelo. Objetivo: categoría del objeto.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 0cbaa358133e002aa5975b835a4bb49fa77e61e1abe2fb78c75f090d2f1a7bd6 | cnn | COMPLETED | Nuevo | 301 | {"epochs": 100} | df30febfcd52-bfbef3c4 | {"accuracy": 0.6081926203877424, "confusion_matrix": [[1473, 225, 115], [575, 388, 254], [76, 8, 84]]} | {"accuracy": 0.7143249931262029, "confusion_matrix": [[1823, 120, 96], [577, 742, 163], [71, 12, 33]]} | 4689.174 s | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 0cbaa358133e002aa5975b835a4bb49fa77e61e1abe2fb78c75f090d2f1a7bd6 | 1 | e742a051c2cd-2e2c4787 | REASSIGNED | No registrada |
| 0cbaa358133e002aa5975b835a4bb49fa77e61e1abe2fb78c75f090d2f1a7bd6 | 2 | edb1a7fc5a0c-af99fdb4 | REASSIGNED | No registrada |
| 0cbaa358133e002aa5975b835a4bb49fa77e61e1abe2fb78c75f090d2f1a7bd6 | 3 | df30febfcd52-bfbef3c4 | COMPLETED | 94.780 s |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Entrenamiento individual (574e3d38439a4c4074160b45a1bff76194ea547e9c750d140e42a399fb218ee2)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `nuscenes-mini-ce094cf8e7333066f3087cf9cf4b8a9fa5cddbee35fd9d188d25e0c486479732`
- Dataset: v1.0-mini
- Categorías: vehiculo, peaton, otros
- train (6 escenas): 2fc3753772e241f2ab2cd16a784cc680, 325cef682f064c55a255f2625c533b75, 6f83169d067343658251f72e1dd17dbc, bebf5f5b2a674631ab5c88fd1aa9e87a, c5224b9b454b4ded9b5d2d2634bbda8a, cc8c0bf57f984915a77078b10eb33198
- val (2 escenas): d25718445d89453381c659b9c8734939, de7d80a1f5fb4c3e82ce8a4f213b450a
- test (2 escenas): e233467e827140efa4b42d2b4c435855, fcbccedd61424f1b85dcbf8f897f9754
- `cnn`: Recortes RGB redimensionados al tamaño del modelo. Objetivo: categoría del objeto.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| b3f034ee64ce1eb0b2c58c1dd35146bd5833629e806a67a9cf13a7dcd7549a87 | cnn | COMPLETED | Nuevo | 502 | {"epochs": 100} | 5c71c8084970-73d47e5f | {"accuracy": 0.5678549093183239, "confusion_matrix": [[1603, 46, 164], [779, 152, 286], [105, 2, 61]]} | {"accuracy": 0.6549353863073962, "confusion_matrix": [[1896, 43, 100], [786, 450, 246], [73, 7, 36]]} | 470774.536 s | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| b3f034ee64ce1eb0b2c58c1dd35146bd5833629e806a67a9cf13a7dcd7549a87 | 1 | df30febfcd52-bfbef3c4 | REASSIGNED | No registrada |
| b3f034ee64ce1eb0b2c58c1dd35146bd5833629e806a67a9cf13a7dcd7549a87 | 2 | edb1a7fc5a0c-6b5e62ed | REASSIGNED | No registrada |
| b3f034ee64ce1eb0b2c58c1dd35146bd5833629e806a67a9cf13a7dcd7549a87 | 3 | ab4d26122ef8-dc0ed04e | REASSIGNED | No registrada |
| b3f034ee64ce1eb0b2c58c1dd35146bd5833629e806a67a9cf13a7dcd7549a87 | 4 | ab4d26122ef8-dc0ed04e | REASSIGNED | No registrada |
| b3f034ee64ce1eb0b2c58c1dd35146bd5833629e806a67a9cf13a7dcd7549a87 | 5 | 5c71c8084970-73d47e5f | COMPLETED | 198.688 s |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Entrenamiento individual (75c34e93f5514a6c37feab46855bf91915a0752166422dab631c60507a0544cd)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `nuscenes-mini-ce094cf8e7333066f3087cf9cf4b8a9fa5cddbee35fd9d188d25e0c486479732`
- Dataset: v1.0-mini
- Categorías: vehiculo, peaton, otros
- train (6 escenas): 2fc3753772e241f2ab2cd16a784cc680, 325cef682f064c55a255f2625c533b75, 6f83169d067343658251f72e1dd17dbc, bebf5f5b2a674631ab5c88fd1aa9e87a, c5224b9b454b4ded9b5d2d2634bbda8a, cc8c0bf57f984915a77078b10eb33198
- val (2 escenas): d25718445d89453381c659b9c8734939, de7d80a1f5fb4c3e82ce8a4f213b450a
- test (2 escenas): e233467e827140efa4b42d2b4c435855, fcbccedd61424f1b85dcbf8f897f9754
- `linear_regression`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| f22a0c1f9b1ff79a09285a5ee0312af23b2499889412b1c0284fd34a1f1f19f3 | linear_regression | COMPLETED | Nuevo | 1201 | {} | 5b4d72c1da76-27d62152 | {"r2": -1.377573013305664, "rmse": 149.94491175928576} | {"r2": -0.11816716194152832, "rmse": 190.05327172598214} | 8.020 s | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| f22a0c1f9b1ff79a09285a5ee0312af23b2499889412b1c0284fd34a1f1f19f3 | 1 | 5b4d72c1da76-27d62152 | COMPLETED | 1.117 s |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Entrenamiento individual (dafea9511642884202291319ab942f167f7b710d49fa51c98229713a30bbeee4)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `nuscenes-mini-ce094cf8e7333066f3087cf9cf4b8a9fa5cddbee35fd9d188d25e0c486479732`
- Dataset: v1.0-mini
- Categorías: vehiculo, peaton, otros
- train (6 escenas): 2fc3753772e241f2ab2cd16a784cc680, 325cef682f064c55a255f2625c533b75, 6f83169d067343658251f72e1dd17dbc, bebf5f5b2a674631ab5c88fd1aa9e87a, c5224b9b454b4ded9b5d2d2634bbda8a, cc8c0bf57f984915a77078b10eb33198
- val (2 escenas): d25718445d89453381c659b9c8734939, de7d80a1f5fb4c3e82ce8a4f213b450a
- test (2 escenas): e233467e827140efa4b42d2b4c435855, fcbccedd61424f1b85dcbf8f897f9754
- `cnn`: Recortes RGB redimensionados al tamaño del modelo. Objetivo: categoría del objeto.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 3b25ef8966e05c7e609b841165261aa3f756db531af9a680c3dbdf628c11e284 | cnn | COMPLETED | Nuevo | 1301 | {"epochs": 100} | 5c71c8084970-73d47e5f | {"accuracy": 0.6382113821138211, "confusion_matrix": [[1550, 188, 75], [639, 426, 152], [87, 16, 65]]} | {"accuracy": 0.7638163321418752, "confusion_matrix": [[1868, 123, 48], [566, 876, 40], [72, 10, 34]]} | 924.606 s | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 3b25ef8966e05c7e609b841165261aa3f756db531af9a680c3dbdf628c11e284 | 1 | 5b4d72c1da76-27d62152 | REASSIGNED | No registrada |
| 3b25ef8966e05c7e609b841165261aa3f756db531af9a680c3dbdf628c11e284 | 2 | 5c71c8084970-73d47e5f | REASSIGNED | No registrada |
| 3b25ef8966e05c7e609b841165261aa3f756db531af9a680c3dbdf628c11e284 | 3 | ff2ac690520a-40aafd99 | REASSIGNED | No registrada |
| 3b25ef8966e05c7e609b841165261aa3f756db531af9a680c3dbdf628c11e284 | 4 | 5c71c8084970-73d47e5f | COMPLETED | 104.355 s |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-001207c2c25a1a3c67a7fa0a52cb765d78c491b7c8ee94ebba7b087e5f386a45)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `cnn`: Recortes RGB redimensionados al tamaño del modelo. Objetivo: categoría del objeto.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 001207c2c25a1a3c67a7fa0a52cb765d78c491b7c8ee94ebba7b087e5f386a45 | cnn | COMPLETED | No determinado | 43 | {"epochs": 2, "image_size": 32, "num_filters": 4, "num_layers": 2} | 187312ce6255-e9ad3759 | {"accuracy": 0.3333333333333333, "confusion_matrix": [[0, 0, 8], [0, 0, 8], [0, 0, 8]]} | {"accuracy": 0.3333333333333333, "confusion_matrix": [[0, 0, 8], [0, 0, 8], [0, 0, 8]]} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 001207c2c25a1a3c67a7fa0a52cb765d78c491b7c8ee94ebba7b087e5f386a45 | 1 | 187312ce6255-e9ad3759 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-039ee14a2ad0653d7984056499a4f5021336702caf5308cd9840c54e90dd2ccc)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `linear_regression`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 039ee14a2ad0653d7984056499a4f5021336702caf5308cd9840c54e90dd2ccc | linear_regression | COMPLETED | No determinado | 42 | {"alpha": 0.1, "normalize": true, "variant": "ridge"} | dc28be25a09b-6cb68411 | {"r2": 0.9979933500289917, "rmse": 1.1622840044902154} | {"r2": 0.998524010181427, "rmse": 0.9027153339961164} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 039ee14a2ad0653d7984056499a4f5021336702caf5308cd9840c54e90dd2ccc | 1 | dc28be25a09b-6cb68411 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-092913e2a05877e66f0e3846cc95fc61f9a23f1ad0df3e2c0f0c5452aa2e1ba8)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `cnn`: Recortes RGB redimensionados al tamaño del modelo. Objetivo: categoría del objeto.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 092913e2a05877e66f0e3846cc95fc61f9a23f1ad0df3e2c0f0c5452aa2e1ba8 | cnn | COMPLETED | No determinado | 20261123 | {"epochs": 2, "image_size": 32, "num_filters": 4, "num_layers": 2} | f1c343a2a037-1bc45c62 | {"accuracy": 0.3333333333333333, "confusion_matrix": [[8, 0, 0], [8, 0, 0], [8, 0, 0]]} | {"accuracy": 0.3333333333333333, "confusion_matrix": [[8, 0, 0], [8, 0, 0], [8, 0, 0]]} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 092913e2a05877e66f0e3846cc95fc61f9a23f1ad0df3e2c0f0c5452aa2e1ba8 | 1 | f1c343a2a037-1bc45c62 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-0f56368fd0637f98e254ca0c102cdbb65b78cf586fb25aad490c465baaf17465)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 0f56368fd0637f98e254ca0c102cdbb65b78cf586fb25aad490c465baaf17465 | mlp | COMPLETED | No determinado | 21112026 | {"epochs": 2, "hidden_layers": [16, 8], "learning_rate": 0.01} | 830e16bdb5ab-a9f0761b | {"r2": -4.5464335954785176, "rmse": 61.105611460430744} | {"r2": -6.589352942214823, "rmse": 64.7310881225648} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 0f56368fd0637f98e254ca0c102cdbb65b78cf586fb25aad490c465baaf17465 | 1 | 830e16bdb5ab-a9f0761b | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-11171292c43f0570657b6c16615bb138f07c0b83a5b5ddb3f6f0ead67488c6f4)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `cnn`: Recortes RGB redimensionados al tamaño del modelo. Objetivo: categoría del objeto.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 11171292c43f0570657b6c16615bb138f07c0b83a5b5ddb3f6f0ead67488c6f4 | cnn | COMPLETED | No determinado | 21112026 | {"image_size": 16, "learning_rate": 0.001, "num_filters": 8} | ad43cd266620-90b8c0a4 | {"accuracy": 0.6666666666666666, "confusion_matrix": [[8, 0, 0], [0, 0, 8], [0, 0, 8]]} | {"accuracy": 0.6666666666666666, "confusion_matrix": [[8, 0, 0], [0, 0, 8], [0, 0, 8]]} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 11171292c43f0570657b6c16615bb138f07c0b83a5b5ddb3f6f0ead67488c6f4 | 1 | ad43cd266620-90b8c0a4 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-11c55a4351337d39a9d73d0fdbd5ad927de6ede31cde29cf586fd5aa21b71bcb)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `linear_regression`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 11c55a4351337d39a9d73d0fdbd5ad927de6ede31cde29cf586fd5aa21b71bcb | linear_regression | COMPLETED | No determinado | 21112026 | {"alpha": 10.0, "variant": "lasso"} | ad43cd266620-90b8c0a4 | {"r2": 0.8336353898048401, "rmse": 10.582899990871919} | {"r2": 0.8565034866333008, "rmse": 8.900844285330422} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 11c55a4351337d39a9d73d0fdbd5ad927de6ede31cde29cf586fd5aa21b71bcb | 1 | ad43cd266620-90b8c0a4 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-16c97fafce6c99fb7679160f3f936896d35cf6548496215222393b868301874c)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 16c97fafce6c99fb7679160f3f936896d35cf6548496215222393b868301874c | mlp | COMPLETED | No determinado | 20261123 | {"epochs": 2, "hidden_layers": [16, 8]} | e2828985cb05-838733f5 | {"r2": -6.49682617853448, "rmse": 71.0416258094946} | {"r2": -9.04095532376501, "rmse": 74.45571709810973} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 16c97fafce6c99fb7679160f3f936896d35cf6548496215222393b868301874c | 1 | e2828985cb05-838733f5 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-1aad3e818d96a7ca3bcf64e430c48f1e0953dc285bd93d8a80f8e959a5d3427a)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 1aad3e818d96a7ca3bcf64e430c48f1e0953dc285bd93d8a80f8e959a5d3427a | mlp | COMPLETED | No determinado | 43 | {"epochs": 2, "hidden_layers": [16, 8]} | 78ee06c3dc9a-e5a36c92 | {"r2": -6.242691028847472, "rmse": 69.82712330060218} | {"r2": -8.717236334157276, "rmse": 73.24566033433312} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 1aad3e818d96a7ca3bcf64e430c48f1e0953dc285bd93d8a80f8e959a5d3427a | 1 | 78ee06c3dc9a-e5a36c92 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-205e2f7dbdc5915d605ec25a6091f928861764eb73fd38353a5e62e994d28f87)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 205e2f7dbdc5915d605ec25a6091f928861764eb73fd38353a5e62e994d28f87 | mlp | COMPLETED | No determinado | 20261121 | {"epochs": 2, "hidden_layers": [16, 8]} | ad43cd266620-90b8c0a4 | {"r2": -6.219445043607278, "rmse": 69.71497846701418} | {"r2": -8.697588621879696, "rmse": 73.17157304283201} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 205e2f7dbdc5915d605ec25a6091f928861764eb73fd38353a5e62e994d28f87 | 1 | ad43cd266620-90b8c0a4 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-2851c8ec6171f0e91527e97fbf67e9020c00313937de8173d5e9735a8a5e9855)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `cnn`: Recortes RGB redimensionados al tamaño del modelo. Objetivo: categoría del objeto.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 2851c8ec6171f0e91527e97fbf67e9020c00313937de8173d5e9735a8a5e9855 | cnn | COMPLETED | No determinado | 20261124 | {"epochs": 2, "image_size": 32, "num_filters": 4, "num_layers": 2} | e2828985cb05-838733f5 | {"accuracy": 0.3333333333333333, "confusion_matrix": [[8, 0, 0], [8, 0, 0], [8, 0, 0]]} | {"accuracy": 0.3333333333333333, "confusion_matrix": [[8, 0, 0], [8, 0, 0], [8, 0, 0]]} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 2851c8ec6171f0e91527e97fbf67e9020c00313937de8173d5e9735a8a5e9855 | 1 | e2828985cb05-838733f5 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-3809057ae9306ffc012d69c9e0a69585d89d0c831154ad91404e4db16442ea0b)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `cnn`: Recortes RGB redimensionados al tamaño del modelo. Objetivo: categoría del objeto.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 3809057ae9306ffc012d69c9e0a69585d89d0c831154ad91404e4db16442ea0b | cnn | COMPLETED | No determinado | 42 | {"epochs": 2, "image_size": 32, "num_filters": 4, "num_layers": 2} | dc28be25a09b-6cb68411 | {"accuracy": 0.3333333333333333, "confusion_matrix": [[0, 0, 8], [0, 0, 8], [0, 0, 8]]} | {"accuracy": 0.3333333333333333, "confusion_matrix": [[0, 0, 8], [0, 0, 8], [0, 0, 8]]} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 3809057ae9306ffc012d69c9e0a69585d89d0c831154ad91404e4db16442ea0b | 1 | dc28be25a09b-6cb68411 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-39b1e85b7887baf64f54dd624b88debf90f27fe285baf40b899e63b3c5fb6681)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `linear_regression`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 39b1e85b7887baf64f54dd624b88debf90f27fe285baf40b899e63b3c5fb6681 | linear_regression | COMPLETED | No determinado | 21112026 | {"alpha": 0.1, "variant": "ridge"} | 830e16bdb5ab-a9f0761b | {"r2": 0.997998058795929, "rmse": 1.1609180145887477} | {"r2": 0.998521089553833, "rmse": 0.9036096387901263} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 39b1e85b7887baf64f54dd624b88debf90f27fe285baf40b899e63b3c5fb6681 | 1 | 830e16bdb5ab-a9f0761b | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-41b229755e302bc71d26268b8a946d97070c4a4087c86091a35ed42f6ecbf088)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `cnn`: Recortes RGB redimensionados al tamaño del modelo. Objetivo: categoría del objeto.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 41b229755e302bc71d26268b8a946d97070c4a4087c86091a35ed42f6ecbf088 | cnn | COMPLETED | No determinado | 21112026 | {"image_size": 32, "learning_rate": 0.01, "num_filters": 4} | 830e16bdb5ab-a9f0761b | {"accuracy": 1.0, "confusion_matrix": [[8, 0, 0], [0, 8, 0], [0, 0, 8]]} | {"accuracy": 1.0, "confusion_matrix": [[8, 0, 0], [0, 8, 0], [0, 0, 8]]} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 41b229755e302bc71d26268b8a946d97070c4a4087c86091a35ed42f6ecbf088 | 1 | 830e16bdb5ab-a9f0761b | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-4785a2059e90754a0bd1cfd410c7a3d435822babf8a9b60a95c8fe3cb2966c98)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `cnn`: Recortes RGB redimensionados al tamaño del modelo. Objetivo: categoría del objeto.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 4785a2059e90754a0bd1cfd410c7a3d435822babf8a9b60a95c8fe3cb2966c98 | cnn | COMPLETED | No determinado | 21112026 | {"image_size": 32, "learning_rate": 0.001, "num_filters": 8} | 830e16bdb5ab-a9f0761b | {"accuracy": 0.6666666666666666, "confusion_matrix": [[8, 0, 0], [0, 0, 8], [0, 0, 8]]} | {"accuracy": 0.6666666666666666, "confusion_matrix": [[8, 0, 0], [0, 0, 8], [0, 0, 8]]} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 4785a2059e90754a0bd1cfd410c7a3d435822babf8a9b60a95c8fe3cb2966c98 | 1 | 830e16bdb5ab-a9f0761b | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-4a6301e0ce05d7b3e67d88a616b2a8c990afaf5f214961e845200976e1c6a552)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 4a6301e0ce05d7b3e67d88a616b2a8c990afaf5f214961e845200976e1c6a552 | mlp | COMPLETED | No determinado | 21112026 | {"epochs": 5, "hidden_layers": [32, 16], "learning_rate": 0.001} | 830e16bdb5ab-a9f0761b | {"r2": -6.340729519131619, "rmse": 70.29813394905123} | {"r2": -8.832507506898267, "rmse": 73.67881893308959} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 4a6301e0ce05d7b3e67d88a616b2a8c990afaf5f214961e845200976e1c6a552 | 1 | 830e16bdb5ab-a9f0761b | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-4d983759d1b95e3c7027f27b8131c21b515ec6c71fcc4e0902f7474751db85d2)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `cnn`: Recortes RGB redimensionados al tamaño del modelo. Objetivo: categoría del objeto.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 4d983759d1b95e3c7027f27b8131c21b515ec6c71fcc4e0902f7474751db85d2 | cnn | COMPLETED | No determinado | 44 | {"epochs": 2, "image_size": 32, "num_filters": 4, "num_layers": 2} | 09aa0d6af15c-2ca2eaed | {"accuracy": 0.3333333333333333, "confusion_matrix": [[8, 0, 0], [8, 0, 0], [8, 0, 0]]} | {"accuracy": 0.3333333333333333, "confusion_matrix": [[8, 0, 0], [8, 0, 0], [8, 0, 0]]} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 4d983759d1b95e3c7027f27b8131c21b515ec6c71fcc4e0902f7474751db85d2 | 1 | 09aa0d6af15c-2ca2eaed | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-4f659b8963b32cd2c670aed80c7d35297cd085c22a86df0fd55a96855c9e7caf)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 4f659b8963b32cd2c670aed80c7d35297cd085c22a86df0fd55a96855c9e7caf | mlp | COMPLETED | No determinado | 21112026 | {"epochs": 5, "hidden_layers": [16, 8], "learning_rate": 0.0001} | ad43cd266620-90b8c0a4 | {"r2": -6.193484988760499, "rmse": 69.58951912375167} | {"r2": -8.684595163289984, "rmse": 73.12253267739193} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 4f659b8963b32cd2c670aed80c7d35297cd085c22a86df0fd55a96855c9e7caf | 1 | ad43cd266620-90b8c0a4 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-51c099f2b96aca6b5b69d67f7862d17f1a9aec8138c730348b22a5e575aeede4)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `linear_regression`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 51c099f2b96aca6b5b69d67f7862d17f1a9aec8138c730348b22a5e575aeede4 | linear_regression | COMPLETED | No determinado | 21112026 | {"alpha": 0.01, "variant": "ridge"} | 830e16bdb5ab-a9f0761b | {"r2": 0.998020589351654, "rmse": 1.1543694229693475} | {"r2": 0.9985091090202332, "rmse": 0.9072650946409698} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 51c099f2b96aca6b5b69d67f7862d17f1a9aec8138c730348b22a5e575aeede4 | 1 | 830e16bdb5ab-a9f0761b | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-52711ce22325acd9ef8834ab57bd004fba7df192bb581e8a5896064661961c56)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 52711ce22325acd9ef8834ab57bd004fba7df192bb581e8a5896064661961c56 | mlp | COMPLETED | No determinado | 21112026 | {"epochs": 2, "hidden_layers": [64, 32, 16], "learning_rate": 0.0001} | 830e16bdb5ab-a9f0761b | {"r2": -6.364031358599143, "rmse": 70.40961695788616} | {"r2": -8.876558575701141, "rmse": 73.84368057021705} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 52711ce22325acd9ef8834ab57bd004fba7df192bb581e8a5896064661961c56 | 1 | 830e16bdb5ab-a9f0761b | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-52ea6e5206d40a160388275d178114eb174c34a04ea10a17e31942f0a209d089)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `cnn`: Recortes RGB redimensionados al tamaño del modelo. Objetivo: categoría del objeto.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 52ea6e5206d40a160388275d178114eb174c34a04ea10a17e31942f0a209d089 | cnn | COMPLETED | No determinado | 60 | {"epochs": 8} | 78ee06c3dc9a-e5a36c92 | {"accuracy": 0.3333333333333333, "confusion_matrix": [[0, 0, 8], [0, 0, 8], [0, 0, 8]]} | {"accuracy": 0.3333333333333333, "confusion_matrix": [[0, 0, 8], [0, 0, 8], [0, 0, 8]]} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 52ea6e5206d40a160388275d178114eb174c34a04ea10a17e31942f0a209d089 | 1 | 78ee06c3dc9a-e5a36c92 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-58f3cb7400ac6da9b391a8bc987f74e170653061f62bcb5f5f9fafb9f496fc28)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 58f3cb7400ac6da9b391a8bc987f74e170653061f62bcb5f5f9fafb9f496fc28 | mlp | COMPLETED | No determinado | 21112026 | {"epochs": 2, "hidden_layers": [32, 16], "learning_rate": 0.001} | 830e16bdb5ab-a9f0761b | {"r2": -6.5389637573577595, "rmse": 71.24100135060918} | {"r2": -9.082914885450558, "rmse": 74.61111745347506} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 58f3cb7400ac6da9b391a8bc987f74e170653061f62bcb5f5f9fafb9f496fc28 | 1 | 830e16bdb5ab-a9f0761b | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-59229248a2ae9d44795aaad7e5e7013dd782025ce29193f78618d939c796efb4)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `linear_regression`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 59229248a2ae9d44795aaad7e5e7013dd782025ce29193f78618d939c796efb4 | linear_regression | COMPLETED | No determinado | 43 | {"alpha": 0.1, "normalize": true, "variant": "ridge"} | 78ee06c3dc9a-e5a36c92 | {"r2": 0.9979933500289917, "rmse": 1.1622840044902154} | {"r2": 0.998524010181427, "rmse": 0.9027153339961164} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 59229248a2ae9d44795aaad7e5e7013dd782025ce29193f78618d939c796efb4 | 1 | 78ee06c3dc9a-e5a36c92 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-5c2993c7366130154764c1649c98616842cd93f3ef2c5f1f4d2799202bda5b60)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 5c2993c7366130154764c1649c98616842cd93f3ef2c5f1f4d2799202bda5b60 | mlp | COMPLETED | No determinado | 21112026 | {"epochs": 2, "hidden_layers": [64, 32, 16], "learning_rate": 0.001} | ad43cd266620-90b8c0a4 | {"r2": -6.156873157637329, "rmse": 69.4122049730359} | {"r2": -8.61983359999331, "rmse": 72.87763985355865} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 5c2993c7366130154764c1649c98616842cd93f3ef2c5f1f4d2799202bda5b60 | 1 | ad43cd266620-90b8c0a4 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-60408e8c4439e51e9320e8e07b91fadff17bd8b7e23f9ce88ef75369e1749077)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 60408e8c4439e51e9320e8e07b91fadff17bd8b7e23f9ce88ef75369e1749077 | mlp | COMPLETED | No determinado | 20261122 | {"epochs": 2, "hidden_layers": [16, 8]} | e2828985cb05-838733f5 | {"r2": -6.125912520290298, "rmse": 69.26190457806693} | {"r2": -8.570726702689146, "rmse": 72.69139271068309} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 60408e8c4439e51e9320e8e07b91fadff17bd8b7e23f9ce88ef75369e1749077 | 1 | e2828985cb05-838733f5 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-633ecc5b077ddf5336abebf0eecc4e22daed0929ea323fe17a3abf33960465fa)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `linear_regression`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 633ecc5b077ddf5336abebf0eecc4e22daed0929ea323fe17a3abf33960465fa | linear_regression | COMPLETED | No determinado | 20261123 | {"alpha": 0.1, "normalize": true, "variant": "ridge"} | e2828985cb05-838733f5 | {"r2": 0.9979933500289917, "rmse": 1.1622840044902154} | {"r2": 0.998524010181427, "rmse": 0.9027153339961164} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 633ecc5b077ddf5336abebf0eecc4e22daed0929ea323fe17a3abf33960465fa | 1 | e2828985cb05-838733f5 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-727d8d063de9c5632783f179bd83e60726ea46e55bdc2169d13196127552ba66)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 727d8d063de9c5632783f179bd83e60726ea46e55bdc2169d13196127552ba66 | mlp | COMPLETED | No determinado | 21112026 | {"epochs": 5, "hidden_layers": [64, 32, 16], "learning_rate": 0.0001} | 830e16bdb5ab-a9f0761b | {"r2": -6.327400693320228, "rmse": 70.23427940761015} | {"r2": -8.831421200371675, "rmse": 73.67474974507887} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 727d8d063de9c5632783f179bd83e60726ea46e55bdc2169d13196127552ba66 | 1 | 830e16bdb5ab-a9f0761b | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-73ec9caf3024d3b1bc9241c070619b5d52748c82421b7317d9b5768630bb6590)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `linear_regression`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 73ec9caf3024d3b1bc9241c070619b5d52748c82421b7317d9b5768630bb6590 | linear_regression | COMPLETED | No determinado | 20261121 | {"alpha": 0.1, "normalize": true, "variant": "ridge"} | ad43cd266620-90b8c0a4 | {"r2": 0.9979933500289917, "rmse": 1.1622840044902154} | {"r2": 0.998524010181427, "rmse": 0.9027153339961164} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 73ec9caf3024d3b1bc9241c070619b5d52748c82421b7317d9b5768630bb6590 | 1 | ad43cd266620-90b8c0a4 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-79909d3f491cdae306036a4043445c2401f03f63a43b8c7741650f29541f8a1f)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 79909d3f491cdae306036a4043445c2401f03f63a43b8c7741650f29541f8a1f | mlp | COMPLETED | No determinado | 44 | {"epochs": 2, "hidden_layers": [16, 8]} | 62dcd94e8fd7-a0d8cb34 | {"r2": -6.245521023813215, "rmse": 69.84076475723187} | {"r2": -8.724075015825024, "rmse": 73.27143124519098} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 79909d3f491cdae306036a4043445c2401f03f63a43b8c7741650f29541f8a1f | 1 | 62dcd94e8fd7-a0d8cb34 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-7fcb4086376b338e4c681f938eb5c1793edb70e369f7d85dc96c2decad9a8025)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 7fcb4086376b338e4c681f938eb5c1793edb70e369f7d85dc96c2decad9a8025 | mlp | COMPLETED | No determinado | 21112026 | {"epochs": 5, "hidden_layers": [64, 32, 16], "learning_rate": 0.001} | ad43cd266620-90b8c0a4 | {"r2": -5.479417183245859, "rmse": 66.04533540020067} | {"r2": -7.770389085414376, "rmse": 69.58569146765196} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 7fcb4086376b338e4c681f938eb5c1793edb70e369f7d85dc96c2decad9a8025 | 1 | ad43cd266620-90b8c0a4 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-8570a8625542afa4cec711a7ecf592f9f4bee8e39e0addc64eec23a83ab1301c)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `linear_regression`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 8570a8625542afa4cec711a7ecf592f9f4bee8e39e0addc64eec23a83ab1301c | linear_regression | COMPLETED | No determinado | 20261124 | {"alpha": 0.1, "normalize": true, "variant": "ridge"} | e2828985cb05-838733f5 | {"r2": 0.9979933500289917, "rmse": 1.1622840044902154} | {"r2": 0.998524010181427, "rmse": 0.9027153339961164} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 8570a8625542afa4cec711a7ecf592f9f4bee8e39e0addc64eec23a83ab1301c | 1 | e2828985cb05-838733f5 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-8c91f0752c5c646c1889d4d432129f90c50c3f6f5b37f0309153f5d6a6ec0476)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `cnn`: Recortes RGB redimensionados al tamaño del modelo. Objetivo: categoría del objeto.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 8c91f0752c5c646c1889d4d432129f90c50c3f6f5b37f0309153f5d6a6ec0476 | cnn | COMPLETED | No determinado | 61 | {"epochs": 8} | 187312ce6255-e9ad3759 | {"accuracy": 1.0, "confusion_matrix": [[8, 0, 0], [0, 8, 0], [0, 0, 8]]} | {"accuracy": 1.0, "confusion_matrix": [[8, 0, 0], [0, 8, 0], [0, 0, 8]]} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 8c91f0752c5c646c1889d4d432129f90c50c3f6f5b37f0309153f5d6a6ec0476 | 1 | 187312ce6255-e9ad3759 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-8e2cef7d1f171511def234e25d223035e6b102158b7c4902e6e4feb5f125302c)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `cnn`: Recortes RGB redimensionados al tamaño del modelo. Objetivo: categoría del objeto.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 8e2cef7d1f171511def234e25d223035e6b102158b7c4902e6e4feb5f125302c | cnn | COMPLETED | No determinado | 21112026 | {"image_size": 16, "learning_rate": 0.01, "num_filters": 8} | ad43cd266620-90b8c0a4 | {"accuracy": 1.0, "confusion_matrix": [[8, 0, 0], [0, 8, 0], [0, 0, 8]]} | {"accuracy": 1.0, "confusion_matrix": [[8, 0, 0], [0, 8, 0], [0, 0, 8]]} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 8e2cef7d1f171511def234e25d223035e6b102158b7c4902e6e4feb5f125302c | 1 | ad43cd266620-90b8c0a4 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-8f7796b077d05e555ae5ad5ff228824ca372fb977e01a708cf44b34cba59ab87)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 8f7796b077d05e555ae5ad5ff228824ca372fb977e01a708cf44b34cba59ab87 | mlp | COMPLETED | No determinado | 21112026 | {"epochs": 5, "hidden_layers": [32, 16], "learning_rate": 0.0001} | ad43cd266620-90b8c0a4 | {"r2": -6.650901574308354, "rmse": 71.76793996647284} | {"r2": -9.2305549491809, "rmse": 75.15538590979358} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 8f7796b077d05e555ae5ad5ff228824ca372fb977e01a708cf44b34cba59ab87 | 1 | ad43cd266620-90b8c0a4 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-8ff88f44a5b9ef0ef5c20183119f3e3a1063d6430edcdcd6dfa9c426c3d50de9)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `cnn`: Recortes RGB redimensionados al tamaño del modelo. Objetivo: categoría del objeto.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 8ff88f44a5b9ef0ef5c20183119f3e3a1063d6430edcdcd6dfa9c426c3d50de9 | cnn | COMPLETED | No determinado | 21112026 | {"image_size": 32, "learning_rate": 0.001, "num_filters": 4} | 830e16bdb5ab-a9f0761b | {"accuracy": 0.3333333333333333, "confusion_matrix": [[8, 0, 0], [8, 0, 0], [8, 0, 0]]} | {"accuracy": 0.3333333333333333, "confusion_matrix": [[8, 0, 0], [8, 0, 0], [8, 0, 0]]} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 8ff88f44a5b9ef0ef5c20183119f3e3a1063d6430edcdcd6dfa9c426c3d50de9 | 1 | 830e16bdb5ab-a9f0761b | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-9984b3552cd7b84b8b2758d17a17aeaa6fc1d1fbf1d7baa31220c7c154a46416)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `cnn`: Recortes RGB redimensionados al tamaño del modelo. Objetivo: categoría del objeto.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 9984b3552cd7b84b8b2758d17a17aeaa6fc1d1fbf1d7baa31220c7c154a46416 | cnn | COMPLETED | No determinado | 63 | {"epochs": 8} | 187312ce6255-e9ad3759 | {"accuracy": 0.3333333333333333, "confusion_matrix": [[0, 8, 0], [0, 8, 0], [0, 8, 0]]} | {"accuracy": 0.3333333333333333, "confusion_matrix": [[0, 8, 0], [0, 8, 0], [0, 8, 0]]} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 9984b3552cd7b84b8b2758d17a17aeaa6fc1d1fbf1d7baa31220c7c154a46416 | 1 | 187312ce6255-e9ad3759 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-9b7b072b9bd242f895eda418e0fbd80ccb4e5421b3a392b5c36f963f18590e50)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 9b7b072b9bd242f895eda418e0fbd80ccb4e5421b3a392b5c36f963f18590e50 | mlp | COMPLETED | No determinado | 21112026 | {"epochs": 2, "hidden_layers": [32, 16], "learning_rate": 0.0001} | ad43cd266620-90b8c0a4 | {"r2": -6.677509410198061, "rmse": 71.89263031054539} | {"r2": -9.265186352036972, "rmse": 75.28247910474423} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 9b7b072b9bd242f895eda418e0fbd80ccb4e5421b3a392b5c36f963f18590e50 | 1 | ad43cd266620-90b8c0a4 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-9ba07862f387e34c520805982452395b831225f57b56340eb69313df5bd9586f)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| 9ba07862f387e34c520805982452395b831225f57b56340eb69313df5bd9586f | mlp | COMPLETED | No determinado | 42 | {"epochs": 2, "hidden_layers": [16, 8]} | dc28be25a09b-6cb68411 | {"r2": -6.361667491086041, "rmse": 70.398319154961} | {"r2": -8.875682062135699, "rmse": 73.84040407146686} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| 9ba07862f387e34c520805982452395b831225f57b56340eb69313df5bd9586f | 1 | dc28be25a09b-6cb68411 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-a998375369e1c547cf4cbf242d2ad71d045fedb9b8deceb294ebc5de6321510c)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| a998375369e1c547cf4cbf242d2ad71d045fedb9b8deceb294ebc5de6321510c | mlp | COMPLETED | No determinado | 21112026 | {"epochs": 5, "hidden_layers": [32, 16], "learning_rate": 0.01} | ad43cd266620-90b8c0a4 | {"r2": -2.08544609081647, "rmse": 45.57567967814633} | {"r2": -2.673413628399048, "rmse": 45.03450825304691} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| a998375369e1c547cf4cbf242d2ad71d045fedb9b8deceb294ebc5de6321510c | 1 | ad43cd266620-90b8c0a4 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-ad3510758a8f93221c1556b575841f22fdcb3f80221d7350e95f693e04f5bf09)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `cnn`: Recortes RGB redimensionados al tamaño del modelo. Objetivo: categoría del objeto.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| ad3510758a8f93221c1556b575841f22fdcb3f80221d7350e95f693e04f5bf09 | cnn | COMPLETED | No determinado | 20261121 | {"epochs": 2, "image_size": 32, "num_filters": 4, "num_layers": 2} | ad43cd266620-90b8c0a4 | {"accuracy": 0.3333333333333333, "confusion_matrix": [[0, 0, 8], [0, 0, 8], [0, 0, 8]]} | {"accuracy": 0.3333333333333333, "confusion_matrix": [[0, 0, 8], [0, 0, 8], [0, 0, 8]]} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| ad3510758a8f93221c1556b575841f22fdcb3f80221d7350e95f693e04f5bf09 | 1 | ad43cd266620-90b8c0a4 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-c54878aaa99c231de26dc62281012310bcd59cb3fffe3af4332167d6663a8444)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `linear_regression`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| c54878aaa99c231de26dc62281012310bcd59cb3fffe3af4332167d6663a8444 | linear_regression | COMPLETED | No determinado | 44 | {"alpha": 0.1, "normalize": true, "variant": "ridge"} | 09aa0d6af15c-2ca2eaed | {"r2": 0.9979933500289917, "rmse": 1.1622840044902154} | {"r2": 0.998524010181427, "rmse": 0.9027153339961164} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| c54878aaa99c231de26dc62281012310bcd59cb3fffe3af4332167d6663a8444 | 1 | 09aa0d6af15c-2ca2eaed | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-c7d698731f8dd5a4fd486aef196ea6888e8fc6142be5079455a430d2efd300e0)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `cnn`: Recortes RGB redimensionados al tamaño del modelo. Objetivo: categoría del objeto.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| c7d698731f8dd5a4fd486aef196ea6888e8fc6142be5079455a430d2efd300e0 | cnn | COMPLETED | No determinado | 62 | {"epochs": 8} | 78ee06c3dc9a-e5a36c92 | {"accuracy": 0.6666666666666666, "confusion_matrix": [[8, 0, 0], [0, 8, 0], [8, 0, 0]]} | {"accuracy": 0.6666666666666666, "confusion_matrix": [[8, 0, 0], [0, 8, 0], [8, 0, 0]]} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| c7d698731f8dd5a4fd486aef196ea6888e8fc6142be5079455a430d2efd300e0 | 1 | 78ee06c3dc9a-e5a36c92 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-c7ffad08871dba449f7d3ad242ee1e6b00ebcfd6c8c32cc25443a4d9e39b16e6)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| c7ffad08871dba449f7d3ad242ee1e6b00ebcfd6c8c32cc25443a4d9e39b16e6 | mlp | COMPLETED | No determinado | 21112026 | {"epochs": 5, "hidden_layers": [16, 8], "learning_rate": 0.01} | 830e16bdb5ab-a9f0761b | {"r2": -2.3390291892457244, "rmse": 47.41156446809681} | {"r2": -3.1927210245997495, "rmse": 48.11256434296815} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| c7ffad08871dba449f7d3ad242ee1e6b00ebcfd6c8c32cc25443a4d9e39b16e6 | 1 | 830e16bdb5ab-a9f0761b | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-cb52f5acfc58957754d97f9f469733b3c042b69967c53ecbc96bc8dfa176571f)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `linear_regression`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| cb52f5acfc58957754d97f9f469733b3c042b69967c53ecbc96bc8dfa176571f | linear_regression | COMPLETED | No determinado | 20261122 | {"alpha": 0.1, "normalize": true, "variant": "ridge"} | e2828985cb05-838733f5 | {"r2": 0.9979933500289917, "rmse": 1.1622840044902154} | {"r2": 0.998524010181427, "rmse": 0.9027153339961164} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| cb52f5acfc58957754d97f9f469733b3c042b69967c53ecbc96bc8dfa176571f | 1 | e2828985cb05-838733f5 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-cfe5817c03160499315c86c2f90833d4c0f886a0aa4d6cb7e771bc657b17f514)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `linear_regression`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| cfe5817c03160499315c86c2f90833d4c0f886a0aa4d6cb7e771bc657b17f514 | linear_regression | COMPLETED | No determinado | 21112026 | {"alpha": 10.0, "variant": "ridge"} | 830e16bdb5ab-a9f0761b | {"r2": 0.9923563003540039, "rmse": 2.2684296184717656} | {"r2": 0.9963421821594238, "rmse": 1.421095498174648} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| cfe5817c03160499315c86c2f90833d4c0f886a0aa4d6cb7e771bc657b17f514 | 1 | 830e16bdb5ab-a9f0761b | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-d0e15e675e34201e7c1117ace6a0042cd48abd56836db6505c07e69b85d4fd9d)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `cnn`: Recortes RGB redimensionados al tamaño del modelo. Objetivo: categoría del objeto.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| d0e15e675e34201e7c1117ace6a0042cd48abd56836db6505c07e69b85d4fd9d | cnn | COMPLETED | No determinado | 21112026 | {"image_size": 16, "learning_rate": 0.01, "num_filters": 4} | ad43cd266620-90b8c0a4 | {"accuracy": 1.0, "confusion_matrix": [[8, 0, 0], [0, 8, 0], [0, 0, 8]]} | {"accuracy": 1.0, "confusion_matrix": [[8, 0, 0], [0, 8, 0], [0, 0, 8]]} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| d0e15e675e34201e7c1117ace6a0042cd48abd56836db6505c07e69b85d4fd9d | 1 | ad43cd266620-90b8c0a4 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-db4d8433f51dcdf120ac50fa89d480bb89d15eb3f8b8aa9422b04921ac556447)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `cnn`: Recortes RGB redimensionados al tamaño del modelo. Objetivo: categoría del objeto.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| db4d8433f51dcdf120ac50fa89d480bb89d15eb3f8b8aa9422b04921ac556447 | cnn | COMPLETED | No determinado | 21112026 | {"image_size": 32, "learning_rate": 0.01, "num_filters": 8} | 830e16bdb5ab-a9f0761b | {"accuracy": 1.0, "confusion_matrix": [[8, 0, 0], [0, 8, 0], [0, 0, 8]]} | {"accuracy": 1.0, "confusion_matrix": [[8, 0, 0], [0, 8, 0], [0, 0, 8]]} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| db4d8433f51dcdf120ac50fa89d480bb89d15eb3f8b8aa9422b04921ac556447 | 1 | 830e16bdb5ab-a9f0761b | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-ddaa2cd7f7eeaab29f4f43448ddebf1a9d0182d2c747d62efb0da16b4d1e5d5d)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| ddaa2cd7f7eeaab29f4f43448ddebf1a9d0182d2c747d62efb0da16b4d1e5d5d | mlp | COMPLETED | No determinado | 20261124 | {"epochs": 2, "hidden_layers": [16, 8]} | f1c343a2a037-1bc45c62 | {"r2": -6.2390372891430035, "rmse": 69.80950992365761} | {"r2": -8.714456749089964, "rmse": 73.23518341510281} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| ddaa2cd7f7eeaab29f4f43448ddebf1a9d0182d2c747d62efb0da16b4d1e5d5d | 1 | f1c343a2a037-1bc45c62 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-dfa1164bc9f2fffbf33a8b3bb7e99a87b8fce91affce770fce8cf4408c0cfece)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| dfa1164bc9f2fffbf33a8b3bb7e99a87b8fce91affce770fce8cf4408c0cfece | mlp | COMPLETED | No determinado | 21112026 | {"epochs": 2, "hidden_layers": [16, 8], "learning_rate": 0.0001} | 830e16bdb5ab-a9f0761b | {"r2": -6.212399162704297, "rmse": 69.6809519064841} | {"r2": -8.708059100008954, "rmse": 73.2110638037807} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| dfa1164bc9f2fffbf33a8b3bb7e99a87b8fce91affce770fce8cf4408c0cfece | 1 | 830e16bdb5ab-a9f0761b | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-e297f9b7030c1d9c5dff176c0432ff6804e15c58d9e2bbe845b29abff685d499)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| e297f9b7030c1d9c5dff176c0432ff6804e15c58d9e2bbe845b29abff685d499 | mlp | COMPLETED | No determinado | 21112026 | {"epochs": 5, "hidden_layers": [16, 8], "learning_rate": 0.001} | ad43cd266620-90b8c0a4 | {"r2": -5.888474424506573, "rmse": 68.0982136272219} | {"r2": -8.303060787128, "rmse": 71.66769697054943} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| e297f9b7030c1d9c5dff176c0432ff6804e15c58d9e2bbe845b29abff685d499 | 1 | ad43cd266620-90b8c0a4 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-e635c4a06bd95a00519bd0c75a5183c3fcc8fbf9131ad5c7e4a89e1621d4d4b1)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| e635c4a06bd95a00519bd0c75a5183c3fcc8fbf9131ad5c7e4a89e1621d4d4b1 | mlp | COMPLETED | No determinado | 21112026 | {"epochs": 5, "hidden_layers": [64, 32, 16], "learning_rate": 0.01} | 830e16bdb5ab-a9f0761b | {"r2": -0.459246243304964, "rmse": 31.342850342273035} | {"r2": -0.6172395962224806, "rmse": 29.881176425800973} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| e635c4a06bd95a00519bd0c75a5183c3fcc8fbf9131ad5c7e4a89e1621d4d4b1 | 1 | 830e16bdb5ab-a9f0761b | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-e9aa77a0a2fe2669df8edbcb7b3f1c34ec3f1c33675efd73ecbe1bfa4715bb9c)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `cnn`: Recortes RGB redimensionados al tamaño del modelo. Objetivo: categoría del objeto.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| e9aa77a0a2fe2669df8edbcb7b3f1c34ec3f1c33675efd73ecbe1bfa4715bb9c | cnn | COMPLETED | No determinado | 20261122 | {"epochs": 2, "image_size": 32, "num_filters": 4, "num_layers": 2} | e2828985cb05-838733f5 | {"accuracy": 0.3333333333333333, "confusion_matrix": [[0, 8, 0], [0, 8, 0], [0, 8, 0]]} | {"accuracy": 0.3333333333333333, "confusion_matrix": [[0, 8, 0], [0, 8, 0], [0, 8, 0]]} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| e9aa77a0a2fe2669df8edbcb7b3f1c34ec3f1c33675efd73ecbe1bfa4715bb9c | 1 | e2828985cb05-838733f5 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-ee5c8bca6f84c1bc987cf0a20ffbdecb2269f88271f653b79753a053ddd810c7)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `linear_regression`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| ee5c8bca6f84c1bc987cf0a20ffbdecb2269f88271f653b79753a053ddd810c7 | linear_regression | COMPLETED | No determinado | 21112026 | {"alpha": 1.0, "variant": "ridge"} | ad43cd266620-90b8c0a4 | {"r2": 0.9977325201034546, "rmse": 1.2355028625232816} | {"r2": 0.9985988140106201, "rmse": 0.8795497318886969} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| ee5c8bca6f84c1bc987cf0a20ffbdecb2269f88271f653b79753a053ddd810c7 | 1 | ad43cd266620-90b8c0a4 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-ef5e517c15d0dcd96803ea48fcf0039f4861b096a076d8f19e3324e0f3008d42)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| ef5e517c15d0dcd96803ea48fcf0039f4861b096a076d8f19e3324e0f3008d42 | mlp | COMPLETED | No determinado | 21112026 | {"epochs": 2, "hidden_layers": [16, 8], "learning_rate": 0.001} | 830e16bdb5ab-a9f0761b | {"r2": -6.09672510654711, "rmse": 69.11991038563889} | {"r2": -8.563921762140124, "rmse": 72.66554040065174} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| ef5e517c15d0dcd96803ea48fcf0039f4861b096a076d8f19e3324e0f3008d42 | 1 | 830e16bdb5ab-a9f0761b | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-f4c4af2dc49e21db2986408a73492cfa29dc9c8c1d5ccea4ddb65f138a5f7c5e)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| f4c4af2dc49e21db2986408a73492cfa29dc9c8c1d5ccea4ddb65f138a5f7c5e | mlp | COMPLETED | No determinado | 21112026 | {"epochs": 2, "hidden_layers": [64, 32, 16], "learning_rate": 0.01} | 830e16bdb5ab-a9f0761b | {"r2": -2.972179112644933, "rmse": 51.71167106010137} | {"r2": -3.7739430336557787, "rmse": 51.339201620660944} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| f4c4af2dc49e21db2986408a73492cfa29dc9c8c1d5ccea4ddb65f138a5f7c5e | 1 | 830e16bdb5ab-a9f0761b | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-f66a07219da03a54c29971c0604daf4dd696e549a2b462760ea90f26edaf3c16)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `cnn`: Recortes RGB redimensionados al tamaño del modelo. Objetivo: categoría del objeto.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| f66a07219da03a54c29971c0604daf4dd696e549a2b462760ea90f26edaf3c16 | cnn | COMPLETED | No determinado | 21112026 | {"image_size": 16, "learning_rate": 0.001, "num_filters": 4} | ad43cd266620-90b8c0a4 | {"accuracy": 0.3333333333333333, "confusion_matrix": [[8, 0, 0], [8, 0, 0], [8, 0, 0]]} | {"accuracy": 0.3333333333333333, "confusion_matrix": [[8, 0, 0], [8, 0, 0], [8, 0, 0]]} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| f66a07219da03a54c29971c0604daf4dd696e549a2b462760ea90f26edaf3c16 | 1 | ad43cd266620-90b8c0a4 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-f7359f05c4e3723057e25e76102761afa735c40aa942fdced3f6627f60481b71)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `linear_regression`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| f7359f05c4e3723057e25e76102761afa735c40aa942fdced3f6627f60481b71 | linear_regression | COMPLETED | No determinado | 21112026 | {"alpha": 0.01, "variant": "lasso"} | ad43cd266620-90b8c0a4 | {"r2": 0.9980418682098389, "rmse": 1.1481467676980484} | {"r2": 0.9985519647598267, "rmse": 0.8941358000365565} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| f7359f05c4e3723057e25e76102761afa735c40aa942fdced3f6627f60481b71 | 1 | ad43cd266620-90b8c0a4 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-f74973c09754351e9138d4d9eb40a311ec93e5764fa95062b84eabdab672a391)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `mlp`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| f74973c09754351e9138d4d9eb40a311ec93e5764fa95062b84eabdab672a391 | mlp | COMPLETED | No determinado | 21112026 | {"epochs": 2, "hidden_layers": [32, 16], "learning_rate": 0.01} | ad43cd266620-90b8c0a4 | {"r2": -5.1785440026692084, "rmse": 64.49369745733881} | {"r2": -7.346162186599901, "rmse": 67.88188774329828} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| f74973c09754351e9138d4d9eb40a311ec93e5764fa95062b84eabdab672a391 | 1 | ad43cd266620-90b8c0a4 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-f784fd0adc77dbecfa81b0d8fd1451fac426a87751c32165ac339c223ad6af5e)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `linear_regression`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| f784fd0adc77dbecfa81b0d8fd1451fac426a87751c32165ac339c223ad6af5e | linear_regression | COMPLETED | No determinado | 21112026 | {"alpha": 0.1, "variant": "lasso"} | 830e16bdb5ab-a9f0761b | {"r2": 0.9979580640792847, "rmse": 1.1724485900930295} | {"r2": 0.9987602829933167, "rmse": 0.8273167534621078} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| f784fd0adc77dbecfa81b0d8fd1451fac426a87751c32165ac339c223ad6af5e | 1 | 830e16bdb5ab-a9f0761b | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.

## Trabajo histórico (agrupación original desconocida) (historico-ffc686f14d7d7a862ce55123ac6ccb110682f3394f9d364fb2c9fa1ac6b7e99b)

Estado: **COMPLETED**

### Objetivo

Registrar la ejecución y sus resultados.

### Hipótesis

Sin hipótesis previa registrada.

### Modelo y datos

- Versión de datos: `mock-v1`
- Particiones y categorías: sin manifiesto asociado.
- `linear_regression`: Ancho, largo, alto, distancia, visibilidad, número de puntos de radar y velocidad. Objetivo: número de puntos LiDAR.

### Resultados

| Job ID | Modelo | Estado | Origen | Semilla | Hiperparámetros enviados | Worker | Validación | Prueba | Tiempo total | Error |
|---|---|---|---|---:|---|---|---|---|---|---|
| ffc686f14d7d7a862ce55123ac6ccb110682f3394f9d364fb2c9fa1ac6b7e99b | linear_regression | COMPLETED | No determinado | 21112026 | {"alpha": 1.0, "variant": "lasso"} | ad43cd266620-90b8c0a4 | {"r2": 0.9889235496520996, "rmse": 2.730700918213165} | {"r2": 0.9936862587928772, "rmse": 1.867042759348973} | No registrada | — |

### Intentos

| Job ID | Intento | Worker | Estado | Duración medida en el worker |
|---|---:|---|---|---|
| ffc686f14d7d7a862ce55123ac6ccb110682f3394f9d364fb2c9fa1ac6b7e99b | 1 | ad43cd266620-90b8c0a4 | COMPLETED | No registrada |

### Conclusión

**Borrador automático.** No concluyente. Falta una comparación controlada con resultados completos.
