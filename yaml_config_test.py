import yaml

config = yaml.safe_load(open("config.yaml"))

print(config)
celltype_col = config.get("celltype_column_name", "celltype")

print(celltype_col)