
Documentation for cellranger_count.cwl
======================================


**This page is auto-generated. Do not edit.**
# Overview


Run Cell Ranger Count
# Docker Requirement


registry.gsc.wustl.edu/alex.paul/cellranger:6.0.0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|chemistry||Assay configuration used, default 'auto' should usually work without issue|string?||
|fastq_directory||Array of directories containing fastq files|Directory[]||
|reference||Transcriptome reference compatible with input species and Cell Ranger|Directory||
|sample_name||Sample name, must be same as name specified in sample sheet in previous mkfastq step|string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|out_dir|||Directory||
