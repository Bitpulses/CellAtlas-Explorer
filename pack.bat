@echo off

rem ====================================================================
rem Clean up old package if it exists
rem ====================================================================
if exist "cellatlas_explorer.tar.gz" (
    echo ---------------------------------
    echo ^> Removing old archive...
    echo ---------------------------------
    echo.
    del /f /q "cellatlas_explorer.tar.gz"
)

rem ====================================================================
rem Start packing with exclusions
rem ====================================================================
echo ---------------------------------
echo ^> Packing cellatlas_explorer...
echo ---------------------------------
echo.
tar ^
  --exclude="__pycache__" ^
  --exclude=".ipynb_checkpoints" ^
  --exclude="*.out" ^
  --exclude="*.log" ^
  -cvzf cellatlas_explorer.tar.gz .

echo.
echo ---------------------------------
echo ^> Packing completed successfully!