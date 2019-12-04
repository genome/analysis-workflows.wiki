
Documentation for cellranger_atac_count.cwl
===========================================


**This page is auto-generated. Do not edit.**
# Overview


Run Cell Ranger ATAC Count
# Docker Requirement


registry.gsc.wustl.edu/mgi/cellranger-atac:1.0.1
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|fastq_directory||Array of directories containing fastq files|Directory[]||
|reference||Transcriptome reference compatible with input species and Cell Ranger|Directory||
|sample_name||Sample name, must be same as name specified in sample sheet in previous cellranger-atac mkfastq step|string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|out_dir|||Directory||
