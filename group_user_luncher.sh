#!/usr/bin/bash
#SBATCH -J cellatlas
#SBATCH -N 1
#SBATCH --ntasks-per-node=1
#SBATCH -p cpu
#SBATCH --mem=150G
#SBATCH -o cellatlas.out
#SBATCH -e cellatlas.out

~/software/miniconda3/envs/cellatlas_explorer/bin/python \
	~/projects/CellAtlas_Explorer/cellatlas_explorer_luncher_args.py -p 20265
