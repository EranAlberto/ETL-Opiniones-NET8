# Tablero de opiniones — etapa 4
Eran Alberto Jimenez Abreu | Electiva 1 – Big Data

Abra `Tablero_Opiniones.html` en Edge o Chrome. Los filtros de fuente y fecha recalculan los indicadores a partir de los 15 hechos extraídos de la base SQLite de la etapa 3. El HTML es autónomo, sin servidor ni conexión a Internet.

Para regenerar el HTML desde una base actualizada, sitúese en la raíz del repositorio y ejecute (Python 3):

```powershell
python .\ETL-Opiniones\docs\tablero\generar_tablero.py .\ETL-Opiniones\src\ETL.Opiniones\Data\warehouse.db
```

Si la base no existe, ejecute antes el ETL con `dotnet run --project ETL-Opiniones/src/ETL.Opiniones/ETL.Opiniones.csproj`. La generación valida integridad, claves foráneas y duplicados. No modifica la base.

Indicadores: SUM(Cantidad), clientes vinculados (claves distintas), fuentes, distribución por fecha y fuente. Los registros de API contienen títulos, no personas verificadas. Este proyecto analiza opiniones, no importes de ventas. El tablero se implementó en HTML y JavaScript; no es un archivo de Power BI.
