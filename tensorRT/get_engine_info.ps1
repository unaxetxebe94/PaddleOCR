# get_engine_info.ps1
param(
    [Parameter(Mandatory=$true)]
    [string]$EnginePath
)

# Llamada a Python dentro del entorno conda, pasando el argumento
conda run -n lp python get_engine_info.py $EnginePath