
Documentation for single_cell_rnaseq.cwl
========================================


**This page is auto-generated. Do not edit.**
# Overview


Running cellranger count and lineage inference
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|chemistry|||string?||
|reference|||Directory||
|sample_name|||string||
|fastq_directory|||Directory[]||
|lineage_min_cells|||int?||
|lineage_min_features|||int?||
|lineage_reference_data|||string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|counts_out_dir|||Directory||
|lineage_cellmatch_lineage_out_dir|||Directory||
