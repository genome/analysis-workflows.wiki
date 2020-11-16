
Documentation for cellranger_vdj.cwl
====================================


**This page is auto-generated. Do not edit.**
# Overview


Run Cell Ranger V(D)J
# Docker Requirement


registry.gsc.wustl.edu/alex.paul/cellranger:4.0.0
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|fastq_directory||Array of directories containing fastq files|Directory[]||
|reference||Transcriptome reference compatible with input species and Cell Ranger VDJ|Directory||
|sample_name||Sample name, must be same as name specified in sample sheet in previous mkfastq step|string||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|out_dir|||Directory||
