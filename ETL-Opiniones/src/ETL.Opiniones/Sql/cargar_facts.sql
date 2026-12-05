INSERT INTO FactOpiniones(IdOrigen, FuenteId, ClienteId, FechaId, Cantidad)
VALUES ($id, (SELECT FuenteId FROM DimFuente WHERE Nombre = $fuente),
 (SELECT ClienteId FROM DimCliente WHERE Nombre = $cliente AND Fuente = $fuente),
 COALESCE((SELECT FechaId FROM DimFecha WHERE Fecha = $fecha), 0), 1)
ON CONFLICT(FuenteId, IdOrigen) DO NOTHING;
