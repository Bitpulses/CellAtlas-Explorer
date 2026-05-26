#!/usr/bin/bash

## Clean up old package if it exists
if [ -f "cellatlas_explorer.tar.gz" ]; then
        echo "---------------------------------"
    echo "> Removing old archive..."
        echo "---------------------------------"
        echo
    rm -f cellatlas_explorer.tar.gz
fi

## Start packing with exclusions
echo "---------------------------------"
echo "> Packing cellatlas_explorer..."
echo "---------------------------------"
echo
tar \
  --exclude="__pycache__" \
  --exclude=".ipynb_checkpoints" \
  --exclude="*.out" \
  --exclude="*.log" \
  -cvzf cellatlas_explorer.tar.gz .

echo
echo "---------------------------------"
echo "> Packing completed successfully!"
