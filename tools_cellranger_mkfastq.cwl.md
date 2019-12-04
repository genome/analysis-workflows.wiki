
Documentation for cellranger_mkfastq.cwl
========================================


**This page is auto-generated. Do not edit.**
# Overview


Run Cell Ranger mkfastq
# Docker Requirement


registry.gsc.wustl.edu/alex.paul/cellranger:3.1.0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|bcl_directory||Directory of the Illumina BCL run|Directory||
|simple_sample_csv||input simple sample CSV used to describe the way to demultiplex the flowcell|File||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|samplesheet_csv|||File||
|fastq_dir|||Directory||
