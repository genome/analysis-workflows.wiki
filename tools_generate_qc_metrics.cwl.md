
Documentation for generate_qc_metrics.cwl
=========================================


**This page is auto-generated. Do not edit.**
# Overview


Picard: RNA Seq Metrics
# Docker Requirement


mgibio/rnaseq
# Inputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|refFlat|||File||
|ribosomal_intervals|||File?||
|strand|||['null', {'type': 'enum', 'symbols': ['first', 'second', 'unstranded']}]||
|bam|||File||

# Outputs

|Name|Label|Description|Type|Secondary Files|
| :--- | :--- | :--- | :--- | :--- |
|metrics|||File||
|chart|||File?||
