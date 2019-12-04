
Documentation for cellmatch_lineage.cwl
=======================================


**This page is auto-generated. Do not edit.**
# Overview


Running a script to identify lineage of cells
# Docker Requirement


mgibio/scrna_lineage_inference:0.2
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|sample_name|||string||
|cellranger_out_dir|||Directory||
|lineage_reference_data|||string||
|lineage_min_cells|||int?||
|lineage_min_features|||int?||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|cellmatch_out_dir|||Directory||
