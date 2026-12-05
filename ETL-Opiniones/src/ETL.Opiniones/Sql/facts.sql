CREATE TABLE IF NOT EXISTS FactOpiniones (
 OpinionId INTEGER PRIMARY KEY,
 IdOrigen TEXT NOT NULL CHECK(length(trim(IdOrigen)) > 0),
 FuenteId INTEGER NOT NULL REFERENCES DimFuente(FuenteId),
 ClienteId INTEGER NOT NULL REFERENCES DimCliente(ClienteId),
 FechaId INTEGER NOT NULL REFERENCES DimFecha(FechaId),
 Cantidad INTEGER NOT NULL DEFAULT 1 CHECK(Cantidad = 1),
 UNIQUE(FuenteId, IdOrigen)
);
