# Nombres 
Fatima Perales González – 333421 

Elizabeth Espinosa Celaya – 333308 

Edith Paz Figueroa – 333370 

David Martínez Molina – 271172 

Ingrid Fernanda García Espino – 333346 

# Servidor distribuido de pipelines de entrenamiento

El coordinador, los workers, el cliente y el dashboard usan Python 3.11. Los workers ejecutan trabajos completos de Ridge/Lasso, MLP y CNN en CPU. MLP y CNN guardan checkpoints por época en el volumen compartido. El coordinador conserva la cola en `/state/queue.json` y reasigna un trabajo cuando su worker supera 6 s sin heartbeat o cuando vence el plazo del modelo. Los plazos son 30 s para regresión lineal, 180 s para MLP y 600 s para CNN.

## Clúster y prueba distribuida

Desde la raíz del repositorio, con Docker Desktop iniciado, ejecuta en PowerShell:

```powershell
$env:COORDINATOR_BIND_IP = '127.0.0.1'
docker compose up -d --build --scale worker=2 --wait
docker compose ps
Get-Content -Raw scripts/smoke.py | docker compose exec -T worker python - distributed
docker compose exec -T coordinator python -m unittest -v
```

El dashboard está en [http://127.0.0.1:8080](http://127.0.0.1:8080). Muestra workers, asignaciones, estados y métricas mediante SSE. La pérdida de entrenamiento de MLP y CNN aparece al terminar cada época. Ridge y Lasso reportan sus métricas al completar el ajuste. El contador `REASSIGNED` acumula reasignaciones y el trabajo vuelve a `PENDING`.

Los resultados quedan en `/shared/checkpoints/results/<job_id>/<attempt>/`. El smoke imprime los tres estados y sus métricas. Cambia `--seed` para entrenar tres trabajos nuevos aunque ya existan resultados con la semilla anterior.

```powershell
Get-Content -Raw scripts/smoke.py | docker compose exec -T worker python - distributed --seed 43
docker compose logs coordinator worker dashboard
docker compose down
```

Si necesitas crear datos de demostración en una carpeta vacía, ejecuta `python scripts/prepare_data.py --mock --output data/processed` con las dependencias del worker. Para usar nuScenes-mini instala también `scripts/requirements-nuscenes.txt` y ejecuta `python scripts/prepare_data.py --nuscenes-dir <ruta>`.

## Coordinador y workers en PCs distintas por NetBird

Usa la misma revisión del proyecto y Docker Desktop en las cuatro PCs. Configura el archivo local `.env` en la raíz de cada equipo con la IP real de NetBird del coordinador y su puerto publicado. El archivo está ignorado por Git.

```dotenv
COORDINATOR_HOST=100.90.80.10
COORDINATOR_PORT=50051
```

En la PC del coordinador, permite ese puerto TCP para los peers worker. El dashboard queda disponible en `http://127.0.0.1:8080` en esa PC.

```powershell
docker compose stop worker
docker compose up -d --build --wait coordinator dashboard
```

Cada PC worker debe tener su propia descarga de nuScenes-mini. Por defecto se monta `data/v1.0-mini`, que debe contener `samples/` y `v1.0-mini/` con los JSON. Si la descarga está en otro directorio, agrega `NUSCENES_DIR` con su ruta al `.env` de esa PC.

En **una PC worker de referencia**, desde la raíz del proyecto y con los workers locales detenidos, genera los datos y anota el valor que sale después de `DATA_VERSION=`.

```powershell
docker compose -f compose.workers.yml run --build --rm prepare-data
```

Agrega `DATA_VERSION=<valor completo impreso por el preparador>` al `.env` de **cada PC worker**, incluida la de referencia. Comprueba el puerto e inicia los workers. Si necesitas sustituir la configuración para una ejecución, puedes pasar `-Coordinator` y `-DataVersion`.

```powershell
$ip = '100.90.80.10'
Test-NetConnection $ip -Port 50051
./scripts/start_workers.ps1
```

Para varios workers en una misma PC, añade `-Workers 2` o la cantidad que corresponda. Todos leen el mismo `data/processed` en modo de solo lectura. La preparación usa un contenedor temporal con acceso de escritura a esa carpeta y de solo lectura a los datos originales. El manifiesto guarda la huella de las fuentes, las versiones de las dependencias, la partición por escena, las categorías y el SHA-256 de cada salida. Si todo coincide, reutiliza los archivos. Si debe reconstruirlos, publica los archivos preparados solo después de comprobar la versión de referencia. Si ya hay workers activos y la salida necesita regenerarse, el comando falla. Detén los workers con `docker compose -f compose.workers.yml stop worker` antes de regenerar.

El valor por defecto agrupa las etiquetas en vehículo, peatón y otros. Para usar las categorías originales, añade `--all-classes` al comando de preparación de referencia y `-AllClasses` a los comandos de arranque en todas las PCs. Ese modo produce una versión distinta.

Antes de enviar entrenamientos, comprueba que el comando de arranque terminó correctamente con **la misma versión en cada PC** y que todos los workers esperados aparecen en el dashboard. Desde la raíz del proyecto en la PC coordinadora, usa esa versión en el cliente Docker.

```powershell
$version = 'PEGA_AQUÍ_LA_DATA_VERSION_COMPLETA'
$job = docker compose run --rm client submit linear_regression --data-version $version --seed 42 | ConvertFrom-Json
docker compose run --rm client status $job.job_id
```

La regresión lineal usa Ridge por defecto. El cliente temporal usa el perfil `tools` y se conecta por gRPC a `coordinator:50051` en la red de Compose. En el dashboard, busca el `job_id` en **Trabajos** y comprueba que aparezca como `COMPLETED`. Compara el `worker_id` devuelto por `status` con la columna **Nodo** de la tabla **Workers**. Cambia la semilla si ya enviaste esa configuración y quieres forzar una ejecución nueva.

Con volúmenes de checkpoints locales, los modelos quedan en la PC que ejecutó cada trabajo. La prueba distribuida de la sección anterior espera encontrar los modelos desde el contenedor desde el que se invoca y sirve para el clúster en una sola PC.

## Cliente Python

Instala las dependencias del cliente en un entorno Python 3.11. El cliente usa `127.0.0.1:50051` por defecto. Puedes indicar otro destino con `--address` antes del subcomando o con la variable `COORDINATOR`.

```powershell
python -m pip install -r client/requirements.txt
python --% client/cli.py submit linear_regression --params "{\"variant\":\"ridge\",\"alpha\":0.1}"
python --% client/cli.py submit mlp --params "{\"hidden_layers\":[16,8]}" --grid "{\"epochs\":[2,5],\"learning_rate\":[0.001,0.01]}"
python client/cli.py status JOB_ID_1 JOB_ID_2
```

## Benchmark de 34 trabajos

El conjunto contiene 8 trabajos Ridge/Lasso, 18 MLP y 8 CNN. Instala las dependencias CPU de los pipelines para que `--baseline` pueda ejecutarlos directamente, en secuencia, en el Python local. Usa la misma versión de datos y semilla en ambos modos.

```powershell
python -m pip install -r worker/requirements.txt
python client/cli.py benchmark --baseline --distributed --seed 73 --data data/processed --output benchmark
```

También puedes ejecutar los modos por separado usando el mismo `--output`, `--seed` y `--data-version`. El CLI guarda los tiempos y métricas en `benchmark.json` y `benchmark.csv`. Calcula la reducción porcentual cuando ambas mediciones son comparables. Para repetir la medición distribuida, usa una semilla nueva en ambos modos. Si se reutilizan resultados o hay trabajos fallidos, se guardan las métricas y los tiempos, y el porcentaje queda vacío.

## Bitácora automática de experimentos

En la PC coordinadora, inicia o actualiza el coordinador y el dashboard.

```powershell
docker compose up -d --build --wait coordinator dashboard
```

Abre `docs/bitacora-experimentos.md`. Envía un entrenamiento o grid search por el flujo normal del cliente y busca el `job_id` impreso en la terminal. El coordinador actualiza el Markdown al aceptar el envío y al cambiar los estados. Si repites el mismo envío, el grupo conserva su ID y registra la reutilización. El benchmark distribuido agrupa sus 34 configuraciones como conjunto de referencia. Las demás ejecuciones se registran sin clasificarlas como experimentos propios académicos.

La cola persistente conserva los trabajos y sus grupos. Si el Markdown no se puede escribir, el coordinador mantiene el entrenamiento en marcha y reintenta la exportación. Al reiniciar, reconstruye el informe a partir de la cola. Si hay un `docs/nuscenes-manifest.json` que coincide con la `DATA_VERSION`, la bitácora también muestra sus particiones y categorías.

La duración del intento se mide en el worker durante el pipeline. El tiempo total incluye la cola y las reasignaciones. Los intentos interrumpidos sin medición y los resultados históricos sin duración aparecen como **No registrada**. El borrador compara únicamente resultados observados y etiqueta como retrospectiva cualquier hipótesis inferida tras una ejecución.

Los registros y las conclusiones guardados con el flujo manual anterior se conservan. Su comando `experiment export` escribe en `docs/bitacora-experimentos-manual.md`, separado del informe automático.

## Regenerar stubs

Requiere Python 3.11 y un shell POSIX. El script genera los stubs Python desde `proto/training.proto` y los copia a los cuatro componentes.

```sh
python -m pip install -r scripts/requirements-codegen.txt
sh scripts/generate.sh
```
